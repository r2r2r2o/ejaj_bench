"""test_0957_88_summarize_po_wydzieleniu_liczy_identycznie — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_88_summarize_po_wydzieleniu_liczy_identycznie():
    """Aliasy liczą identycznie i są odporne na tekstowe pola wyników."""
    from localbench import quality, scoring
    recs = [
        {"key": "a", "domain": "python", "difficulty": 1, "level": 1,
         "score": 1.0, "detail": "ok", "wall_s": 2.0, "tokens_out": 10},
        {"key": "b", "domain": "python", "difficulty": 4, "level": "4",
         "score": "0.5", "detail": "częściowo", "wall_s": 3.0},
        {"key": "c", "domain": "git", "difficulty": 2, "level": 2,
         "score": 1.0, "error": True, "detail": "BLAD: serwer"},
        {"key": "d", "domain": "git", "difficulty": 2, "level": 2,
         "score": 1.0, "error": True,
         "detail": "POMINIĘTO: INFRASTRUKTURA (brak kompilatora)"},
    ]
    a = quality.summarize(recs, planned=4)
    b = scoring.summarize(recs, planned=4)
    assert a == b
    assert a["expected_tasks"] == 4 and a["coverage_pct"] == 50.0
    assert a["infra_skips"] == 1, a["infra_skips"]
    assert a["by_level"]["4"]["pct"] == 50.0
    assert scoring.effective_score("0.5", "4") == 0.5 * 3 ** 0.5
    assert scoring.weight_factor("x") == 1.0 and scoring.weight_factor(None) == 1.0
    assert scoring._count_infra(recs, "llm") == 1
    assert scoring._count_infra(recs, "toolchain") == 1

