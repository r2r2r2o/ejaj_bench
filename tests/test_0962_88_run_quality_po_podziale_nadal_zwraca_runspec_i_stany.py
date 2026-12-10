"""test_0962_88_run_quality_po_podziale_nadal_zwraca_runspec_i_stany — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import ModelConfig, Settings
import os
import sys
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


def test_88_run_quality_po_podziale_nadal_zwraca_runspec_i_stany():
    """„Preserving working behavior": kontrakt #86 nie mógł zniknąć."""
    from localbench import quality
    from localbench.config import ModelConfig
    klucze = [t.key for t in _86_zadania()]
    out = quality.run_quality(_86Klient(), ModelConfig(name="m"), Settings(),
                              keys=klucze, progress=False, shuffle=False)
    assert len(out["run_spec_id"]) == 64
    assert out["planned_keys"] == klucze
    assert set(out["states"]) == set(klucze)
    assert set(out["states"].values()) <= {"scored", "error", "skipped"}
    from localbench.runspec import SCHEMA_VERSION
    assert out["schema_version"] == SCHEMA_VERSION
    assert out["run_spec_ref"]["grader_version"] == "runtime-preflight-v2"
    # pkt 2: odsyłacz z produkcyjnego `run_quality` musi nosić tożsamość zestawu
    # użytego w planie, nie skrót katalogu.
    assert out["run_spec_ref"]["plan_set_label"].startswith("ps-")
    assert len(out["run_spec_ref"]["plan_set_hash"]) == 64
    assert out["expected_tasks"] == len(klucze)

