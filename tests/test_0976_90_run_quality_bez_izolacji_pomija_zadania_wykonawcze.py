"""test_0976_90_run_quality_bez_izolacji_pomija_zadania_wykonawcze — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import ModelConfig, Settings
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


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


def test_90_run_quality_bez_izolacji_pomija_zadania_wykonawcze():
    """Fail-closed w przebiegu: wykonawcze wypada z mianownika, tekstowe zostaje."""
    from localbench import quality, sandbox
    from localbench.config import ModelConfig
    from localbench.tasks import get_tasks
    klucze = ["kod-fizzbuzz", "wiedza-stolice", "basic-dodawanie"]
    rodzaje = {t.key: t.kind for t in get_tasks(keys=klucze)}
    assert rodzaje == {"kod-fizzbuzz": "code", "wiedza-stolice": "text",
                       "basic-dodawanie": "text"}, rodzaje
    with sandbox.bez_izolacji("przebieg bez izolacji"):
        out = quality.run_quality(_86Klient(), ModelConfig(name="m"), Settings(),
                                  keys=klucze, progress=False, shuffle=False)
    stany = out["states"]
    assert stany["kod-fizzbuzz"] == "skipped", stany
    assert all(stany[k] == "scored" for k in klucze[1:]), stany
    assert out["infra_skips"] >= 1, out.get("infra_skips")
    from localbench.runspec import SCHEMA_VERSION
    assert out["run_spec_id"] and out["schema_version"] == SCHEMA_VERSION, \
        "odmowa izolacji nie moze zniszczyc kontraktu RunSpec (#86)"
    rec = next(r for r in out["tasks"] if r["key"] == "kod-fizzbuzz")
    assert "POMINIĘTO" in rec["detail"] and "izolacji" in rec["detail"]

