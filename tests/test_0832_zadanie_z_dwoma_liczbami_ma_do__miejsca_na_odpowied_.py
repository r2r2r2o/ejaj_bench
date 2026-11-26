"""test_0832_zadanie_z_dwoma_liczbami_ma_do__miejsca_na_odpowied_ — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_zadanie_z_dwoma_liczbami_ma_dość_miejsca_na_odpowiedź():
    """Zadanie wymagające policzenia DWÓCH miar nie może ucinać odpowiedzi.

    `dane-pulapka-mediana` miało 400 tokenów i w obu przebiegach kończyło się
    `finish=length` w środku wyliczenia mediany — model nie zdążył podać
    drugiej liczby. To nie błąd modelu, a zbyt niski limit.
    """
    from localbench.tasks import get_tasks

    zad = {t.key: t for t in get_tasks()}["dane-pulapka-mediana"]
    assert zad.max_tokens >= 600, f"limit {zad.max_tokens} ucina odpowiedź"

