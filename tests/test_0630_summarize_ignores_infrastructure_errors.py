"""test_0630_summarize_ignores_infrastructure_errors — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_summarize_ignores_infrastructure_errors():
    """Błąd serwera nie może zaniżać wyniku ani udawać odpowiedzi modelu."""
    from localbench.quality import summarize

    records = [
        {"key": "a", "domain": "git", "difficulty": 1, "score": 1.0},
        {"key": "b", "domain": "git", "difficulty": 2, "score": 0.0},
        {"key": "c", "domain": "logo", "difficulty": 2, "score": 0.0, "error": True},
    ]
    s = summarize(records)
    assert s["answered_tasks"] == 2
    assert s["total_tasks"] == 3
    assert s["model_errors"] == 1
    assert s["pct"] == 50.0            # 1/2, a nie 1/3
    assert "logo" not in s["by_domain"]  # domena z samymi błędami nie istnieje w wyniku

