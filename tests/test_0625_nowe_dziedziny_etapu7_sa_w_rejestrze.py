"""test_0625_nowe_dziedziny_etapu7_sa_w_rejestrze — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_nowe_dziedziny_etapu7_sa_w_rejestrze():
    from localbench.tasks import DOMAINS, get_tasks

    wymagane = {
        "kryptografia": 18, "wektory": 10, "macierze": 12, "algorytmy": 12,
        "struktury_danych": 12, "narzedzia": 8, "logo": 10, "prawdopodobienstwo": 18, "logika": 38,
    }
    assert set(wymagane) <= set(DOMAINS)
    for domain, minimum in wymagane.items():
        ile = len(get_tasks(domains=[domain]))
        assert ile >= minimum, f"{domain}: {ile} < {minimum}"

