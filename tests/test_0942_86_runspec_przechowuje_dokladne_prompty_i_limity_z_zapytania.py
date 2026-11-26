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
    assert ref["grader_version"] == "rpc-danych-v1"
    assert ref["tasks_set_label"]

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

