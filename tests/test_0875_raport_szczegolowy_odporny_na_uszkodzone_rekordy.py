"""test_0875_raport_szczegolowy_odporny_na_uszkodzone_rekordy — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_raport_szczegolowy_odporny_na_uszkodzone_rekordy(tmp_path):
    """`build_rows()` / raport szczegółowy nie może się wywalić na złych typach.

    Wada #24 (zmierzona):
      * `score: null` -> `TypeError: float() argument must be a string or a real
        number, not 'NoneType'` — cały raport MD i CSV wszystkich modeli;
      * `score: "0.5"` -> `ValueError: Unknown format code 'f'` w `write_details`;
      * `quality: "tekst"` / `tasks: "tekst"` -> iterowanie po znakach albo `.get()`
        na stringu.
    """
    from localbench.answers_report import build_rows, write_csv, write_details

    warianty = {
        "score tekst": [{"key": "mat-rownanie", "score": "0.5", "domain": "matematyka", "difficulty": 3}],
        "score None": [{"key": "mat-rownanie", "score": None, "domain": "matematyka", "difficulty": 3}],
        "tasks tekst": "nie-lista",
        "tasks dict": {"a": 1},
        "rekord string": ["x"],
    }
    for nazwa, tasks in warianty.items():
        res = {"meta": {}, "models": [{"name": "m1", "quality": {"tasks": tasks}, "swe": None}]}
        rows = build_rows(res)
        write_details(res, str(tmp_path / f"{nazwa.replace(' ', '_')}.md"))
        write_csv(res, str(tmp_path / f"{nazwa.replace(' ', '_')}.csv"))
        assert isinstance(rows, list)

    # `quality` jako tekst
    res = {"meta": {}, "models": [{"name": "m1", "quality": "nie-slownik", "swe": None}]}
    assert build_rows(res) == []

    # poprawny rekord ze score jako tekst daje werdykt „częściowa 0.50”, nie wyjątek
    res = {"meta": {}, "models": [{"name": "m1", "quality": {"tasks": [
        {"key": "mat-rownanie", "score": "0.5", "domain": "matematyka", "difficulty": 3}]}}]}
    rows = build_rows(res)
    assert len(rows) == 1 and "0.50" in rows[0]["verdict"], rows

