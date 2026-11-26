"""test_0716_etap24_nowe_zadania_v_u_maja_unikalne_klucze — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap24_nowe_zadania_v_u_maja_unikalne_klucze():
    from localbench.tasks import all_tasks

    klucze = [t.key for t in all_tasks()]
    assert len(klucze) == len(set(klucze)), "zduplikowany klucz zadania"

