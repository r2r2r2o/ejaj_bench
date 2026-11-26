"""test_0733_etap26_run_quality_przyjmuje_przelacznik_kolejnosci — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap26_run_quality_przyjmuje_przelacznik_kolejnosci():
    """`shuffle=False` musi zachować kolejność rejestracji (dla starych wyników)."""
    import inspect

    from localbench.quality import run_quality

    sig = inspect.signature(run_quality)
    assert "shuffle" in sig.parameters
    assert sig.parameters["shuffle"].default is True
    assert "shuffle_seed" in sig.parameters

