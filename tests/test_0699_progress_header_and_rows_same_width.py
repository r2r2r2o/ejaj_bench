"""test_0699_progress_header_and_rows_same_width — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_progress_header_and_rows_same_width():
    """Nagłówek i wiersze muszą mieć IDENTYCZNĄ szerokość — inaczej tabela się rozjeżdża.

    Ten test powstał po błędzie: `wynik śr` (8 znaków) miał w nagłówku 8, a w wierszu 7,
    więc nagłówek był o znak dłuższy. Teraz oba buduje `_progress_render`.
    """
    from localbench.quality import PROGRESS_COLUMNS, PROGRESS_HEADER, _progress_render

    oczekiwana = 2 + sum(w for _, w, _ in PROGRESS_COLUMNS) + 2 * (len(PROGRESS_COLUMNS) - 1)
    assert len(PROGRESS_HEADER) == oczekiwana, (
        f"nagłówek ma {len(PROGRESS_HEADER)}, a z definicji kolumn wychodzi {oczekiwana}")

    # wiersz złożony z komórek o dowolnej długości ma tę samą szerokość
    for cells in (
        ["1/1", "B", "krótki", "x", "+", "100.00%", "1.0", "1", "1s", "1s", "—", "80.0%", "83.3%"],
        ["681/681", "U", "bardzo-dlugi-klucz-zadania-ktory-nie-miesci-sie", "dziedzina-dluga",
         "± 100%", "100.00%", "12345.6", "123456", "59m 59s", "12h 34m", "1h 00m", "—", "—"],
        ["136/681", "M", "x", "y", "~", "0.00%", "—", "—", "—", "—", "—", "—", "—"],
        # starsze wywołanie z 11 komórkami: brakujące kolumny v3 dopełnia „—”.
        ["1/1", "B", "x", "y", "+", "100.00%", "1", "1", "1s", "1s", "—"],
    ):
        assert len(_progress_render(cells)) == oczekiwana, cells

