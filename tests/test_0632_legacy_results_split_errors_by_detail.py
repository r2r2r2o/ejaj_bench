"""test_0632_legacy_results_split_errors_by_detail — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_legacy_results_split_errors_by_detail():
    """Stare pliki nie mają pola `_infra` — rozpoznajemy po treści `detail`."""
    from localbench.quality import summarize

    stare = [
        {"key": "pg-podstawy-select", "domain": "postgres", "level": 1, "score": 0.0,
         "error": True, "detail": "POMINIĘTO: INFRASTRUKTURA: brak node lub paczki PGlite (tools/pg)",
         "answer": "SELECT ...", "tokens_out": 40},
        {"key": "x", "domain": "git", "level": 2, "score": 0.0, "error": True,
         "detail": "BLAD: Connection refused"},
    ]
    s = summarize(stare)
    assert (s["model_errors"], s["infra_skips"]) == (1, 1)

