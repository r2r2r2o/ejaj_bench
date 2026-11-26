"""test_0863_autobench_podpina_sie_do_dzialajacego_serwera — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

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


def test_autobench_podpina_sie_do_dzialajacego_serwera(tmp_path, monkeypatch):
    """Wykryty serwer z TYM modelem -> benchmark bez restartu, wynik zapisany, brak bledu.

    Regresja (wada #16): `_bench_existing()` mialo w sygnaturze 9 parametrow
    (w tym `settings`), a wywolywane bylo z 8 -> `TypeError: missing 1 required
    positional argument: 'bench_args'` i **przerwanie calego autobench** za kazdym
    razem, gdy `--skip-loaded` znalazl juz dzialajacy serwer. Test
    `test_autobench_dry_run_lists_models` tego nie lapal, bo konczy sie na `dry_run`,
    czyli PRZED ta linia.
    """
    from localbench import autobench as A

    _jeden_model_gguf(tmp_path)
    out = tmp_path / "out"
    out.mkdir()

    monkeypatch.setattr(A, "_scan_running_servers", lambda ports=None: "http://127.0.0.1:8080")
    monkeypatch.setattr(A, "_server_has_model", lambda base_url, path: True)

    wywolania = []

    def fake_run_one_bench(models_file, outdir, layers, extra_args):
        wywolania.append({"pliki": os.path.basename(models_file), "layers": list(layers),
                          "extra": list(extra_args)})
        yaml_txt = open(models_file, encoding="utf-8").read()
        name = yaml_txt.split('name: "', 1)[1].split('"', 1)[0]
        return _wpis_modelu(name)

    monkeypatch.setattr(A, "run_one_bench", fake_run_one_bench)

    res = A.autobench(models_dir=str(tmp_path), base_args=None, llama_server="atrapa",
                      layers=["quality"], outdir=str(out), settings=Settings(),
                      skip_loaded=True)

    # nie wywalilo sie i naprawde policzylo wynik
    assert len(wywolania) == 1, wywolania
    assert wywolania[0]["layers"] == ["quality"]
    entry = res["models"][0]
    assert entry["name"] == "Mistral-7B-Instruct-v0.3"
    assert entry["errors"] == []
    assert entry["quality"]["pct"] == 50.0

    # plik YAML z modelem powstal i wskazuje na dzialajacy serwer (bez startu nowego)
    yaml_path = out / f"model-{A._slug(entry['name'])}.yaml"
    assert yaml_path.exists()
    yaml_txt = yaml_path.read_text(encoding="utf-8")
    assert "base_url: \"http://127.0.0.1:8080\"" in yaml_txt
    assert entry["name"] in yaml_txt

