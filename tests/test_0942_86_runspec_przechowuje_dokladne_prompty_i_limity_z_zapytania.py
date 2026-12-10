"""test_0942_86_runspec_przechowuje_dokladne_prompty_i_limity_z_zapytania — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import json
from localbench.config import ModelConfig, Settings
import os
import sys
import tempfile
from localbench.tasks import get_tasks

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _86_zadania():
    """Trzy zwykłe zadania tekstowe w kolejności REJESTRU (bez sandboxu)."""
    chciane = {"wiedza-stolice", "basic-dodawanie", "basic-mnozenie"}
    return [t for t in get_tasks() if t.key in chciane][:3]


class _86Klient:
    """Minimalny klient: zapisuje, co NAPRAWDĘ wysłano do serwera."""

    def __init__(self):
        self.wyslane = []

    def reset_context(self):
        return {}

    def chat(self, model, messages, **kw):
        self.wyslane.append((model, messages, kw))

        class R:
            text = "odpowiedz"
            out_tokens = 1
            prompt_tokens = 1
            decode_tps = 1.0
            ttft_s = 0.1
            wall_s = 0.1
            finish_reason = "stop"
            usage = {}
            reasoning = ""
        return R()


def test_86_runspec_przechowuje_dokladne_prompty_i_limity_z_zapytania():
    """Provenance: zapisane prompty == to, co poszło w `client.chat()`.

    Gdyby RunSpec odtwarzał prompt z AKTUALNEGO rejestru przy czytaniu pliku,
    stary wynik po zmianie `build_user_prompt()` kłamałby o swoim źródle.
    """
    import json as _json
    from localbench import quality
    from localbench.config import ModelConfig
    from localbench.runspec import effective_max_tokens

    zadania = _86_zadania()
    klucze = [t.key for t in zadania]
    klient = _86Klient()
    ustawienia = Settings(max_tokens_quality=64)
    out = quality.run_quality(klient, ModelConfig(name="m"), ustawienia,
                              keys=klucze, progress=False, shuffle=False)
    spec = _json.loads(open(out["runspec_path"], encoding="utf-8").read()) \
        if out["runspec_path"] else None
    # bez checkpointu pełny plik nie jest zapisywany, ale spec_id i plan są
    assert out["run_spec_id"] and out["planned_keys"] == klucze
    assert out["states_schema"] == ["pending", "running", "scored", "error", "skipped"]
    # Kompaktowy odsyłacz zostaje w samym bench-*.json — provenance nie ginie,
    # gdy ktoś skopiuje wynik bez pliku runspec-*.json.
    ref = out["run_spec_ref"]
    assert ref["run_spec_id"] == out["run_spec_id"]
    assert ref["planned_count"] == len(klucze)
    assert ref["grader_version"] == "runtime-preflight-v2"
    # pkt 2: odsyłacz nosi tożsamość ZESTAWU UŻYTEGO w planie oraz, osobno,
    # pochodzenie katalogu. Dawniej jedno `tasks_set_label` znaczyło katalog.
    assert ref["plan_set_label"] and len(ref["plan_set_hash"]) == 64
    assert ref["registry_set_label"]

    # Sprawdź zapisany plik RunSpecu przez checkpoint (produkcyjna ścieżka).
    import tempfile
    ckpt = os.path.join(tempfile.mkdtemp(), "checkpoint.json")
    klient2 = _86Klient()
    out2 = quality.run_quality(klient2, ModelConfig(name="m"), ustawienia,
                               keys=klucze, progress=False, shuffle=False,
                               checkpoint_path=ckpt)
    dane = _json.load(open(ckpt, encoding="utf-8"))
    spec = _json.load(open(dane["runspec_path"], encoding="utf-8"))
    assert spec["spec_id"] == dane["run_spec_id"] == out2["run_spec_id"]
    assert spec["planned_keys"] == klucze
    for model, messages, kw in klient2.wyslane:
        # Warstwa v3 (kanał A / samoocena) ma własne system markery i nie jest
        # częścią zapisanego promptu głównego w RunSpecu.
        if messages and str(messages[0].get("content", "")).startswith("LOCALBENCH_V3"):
            continue
        user = messages[1]["content"]
        system = messages[0]["content"]
        znalazl = [k for k, p in spec["prompts"].items() if p["user"] == user]
        assert len(znalazl) == 1, f"wysłany prompt nie jest w RunSpecu: {user[:60]!r}"
        p = spec["prompts"][znalazl[0]]
        assert p["system"] == system
        assert p["user"] == user
        assert p["max_tokens"] == kw["max_tokens"] == 64, \
            f"RunSpec kłamie o limicie: {p['max_tokens']} vs {kw['max_tokens']}"
        assert p["temperature"] == kw["temperature"]
        assert p["seed"] == kw["seed"]
        assert p["max_tokens"] != 2400      # deklaracja zadania ≠ limit wysłany
    for t in zadania:
        assert spec["prompts"][t.key]["max_tokens"] == effective_max_tokens(
            t, ustawienia, 2400)
    assert spec is not None


def test_86_produkcja_domyslnie_wlacza_v3(monkeypatch, tmp_path):
    """B14/A18: conftest ustawia 0, ale produkcja bez zmiennej ma 3 wywolania.

    Dotychczasowy test tylko POMIJAL markery v3 przy `LOCALBENCH_V3=0`,
    wiec nie potwierdzal, ze domyslna produkcja jest dwukanalowa.
    """
    from localbench import quality
    from localbench.v3.config import v3_enabled

    monkeypatch.delenv("LOCALBENCH_V3", raising=False)
    assert v3_enabled() is True

    klient = _86Klient()
    ustawienia = Settings(max_tokens_quality=64)
    out = quality.run_quality(klient, ModelConfig(name="m"), ustawienia,
                              keys=[t.key for t in _86_zadania()],
                              progress=False, shuffle=False,
                              checkpoint_path=str(tmp_path / "prod.json"),
                              runspec_dir=str(tmp_path))
    # 1 glowna odpowiedz + kanal A + samoocena dla kazdego z 3 zadan.
    assert len(klient.wyslane) == 9, klient.wyslane
    assert out["tasks"] and all(r["v3_enabled"] is True for r in out["tasks"])
    markery = [msgs for _, msgs, _ in klient.wyslane
               if msgs and str(msgs[0].get("content", "")).startswith("LOCALBENCH_V3")]
    assert len(markery) == 6
