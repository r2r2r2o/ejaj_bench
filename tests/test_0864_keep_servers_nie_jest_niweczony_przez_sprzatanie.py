"""test_0864_keep_servers_nie_jest_niweczony_przez_sprzatanie — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import Settings
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _jeden_model_gguf(katalog):
    """Katalog z jednym gestym modelem GGUF (Mistral 7B) — do pelnego przebiegu autobench."""
    import struct as _struct

    def _s(t):
        b = t.encode()
        return _struct.pack("<Q", len(b)) + b

    def _kv_str(k, v):
        return _s(k) + _struct.pack("<I", 8) + _s(v)

    def _kv_u32(k, v):
        return _s(k) + _struct.pack("<I", 4) + _struct.pack("<I", v)

    kvs = [_kv_str("general.architecture", "llama"), _kv_u32("llama.block_count", 32),
           _kv_u32("llama.context_length", 32768)]
    path = os.path.join(str(katalog), "Mistral-7B-Instruct-v0.3.Q5_K_M.gguf")
    with open(path, "wb") as fh:
        fh.write(b"GGUF" + _struct.pack("<I", 3) + _struct.pack("<Q", 0) + _struct.pack("<Q", len(kvs)))
        for kv in kvs:
            fh.write(kv)
        fh.write(b"\x00" * 256)
    return path


def _wpis_modelu(name, pct=50.0):
    return {
        "name": name,
        "config": {"base_url": "http://127.0.0.1:8080", "model_id": name},
        "speed": None,
        "quality": {"ok": True, "score": pct / 10.0, "max": 10.0, "pct": pct, "coverage_pct": 100.0,
                    "model_errors": 0, "answered_tasks": 10, "total_tasks": 10,
                    "by_domain": {}, "by_category": {}, "by_difficulty": {}},
        "swe": None, "server": None, "errors": [], "log_tail": "",
        "timings": {"total_s": 12.0},
    }


def test_keep_servers_nie_jest_niweczony_przez_sprzatanie(tmp_path, monkeypatch):
    """`--keep-servers` -> serwer NIE zostaje zamkniety; bez flagi -> zostaje zamkniety.

    Regresja (wada #16b): `finally` zamykal WSZYSTKO z `started_procs`, wiec po
    komunikacie "serwer zostaje uruchomiony (--keep-servers)" chwile pozniej
    drukowalo "zamykam serwer (PID ...)" i flaga nie dzialala wcale.
    """
    from localbench import autobench as A

    _jeden_model_gguf(tmp_path)

    class FakeProc:
        """Proces, ktory naprawde umiera po `stop_server` — jak prawdziwy llama-server.

        Gdyby `poll()` zawsze zwracalo `None` (proces nie do zabicia), `finally`
        ponowilby `stop_server` — i slusznie: to siatka bezpieczenstwa na wypadek,
        gdy pierwsze zamkniecie sie nie udalo.
        """

        def __init__(self, pid=4242):
            self.pid = pid
            self.zywy = True

        def poll(self):
            return None if self.zywy else 0

    class FakeClient:
        def __init__(self, *a, **k):
            pass

        def server_info(self):
            return {}

        def chat(self, *a, **k):
            return type("R", (), {"text": "pong", "reasoning": ""})()

    def _ustaw(monkeypatch, zamkniete):
        monkeypatch.setattr(A, "_scan_running_servers", lambda ports=None: None)
        proc = FakeProc()
        monkeypatch.setattr(A, "start_server",
                            lambda binary, path, port, flags, extra=None: (proc, "/tmp/log.txt", ["x"]))
        monkeypatch.setattr(A, "wait_healthy", lambda base, timeout_s=0, proc=None, log_path=None: (True, None))

        def fake_stop(proc_, port, base=None):
            if proc_.poll() is not None:      # juz zamkniety -> prawdziwy stop_server tez wraca od razu
                return
            zamkniete.append(port)
            proc_.zywy = False

        monkeypatch.setattr(A, "stop_server", fake_stop)
        monkeypatch.setattr(A, "LLMClient", FakeClient)
        monkeypatch.setattr(A, "run_one_bench",
                            lambda mf, od, layers, extra: _wpis_modelu("Mistral-7B-Instruct-v0.3"))

    for keep, oczekiwane in ((True, 0), (False, 1)):
        out = tmp_path / ("keep" if keep else "stop")
        out.mkdir()
        zamkniete = []
        _ustaw(monkeypatch, zamkniete)
        A.autobench(models_dir=str(tmp_path), base_args=None, llama_server="atrapa",
                    layers=["quality"], outdir=str(out), settings=Settings(),
                    keep_servers=keep, skip_loaded=False)
        assert len(zamkniete) == oczekiwane, (
            f"keep_servers={keep}: stop_server wywolane {len(zamkniete)}x, oczekiwano {oczekiwane}")

