"""test_0874_raport_odporny_na_liczby_zapisane_jako_tekst — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_raport_odporny_na_liczby_zapisane_jako_tekst(tmp_path):
    """Raport nie może się wywalić na `"pct": "45.5"` / `null` w pliku wyników.

    Wady #23 (zmierzone) — każda kładła CAŁY raport wszystkich modeli:
      * `score: "1.0"`      -> `ValueError: Unknown format code 'f' for object of type 'str'`
      * `coverage_pct: "100.0"` -> `TypeError: '<' not supported between 'str' and 'float'`
        (już przy sortowaniu rankingu)
      * `pct: "45.50"`      -> `ValueError: Unknown format code 'f'`
      * `coding_pct: "33.3"` -> `ValueError: Unknown format code 'f'`
      * `pct: null`         -> `TypeError: bad operand type for unary -: 'NoneType'`

    Takie pliki powstają przy ręcznej edycji i przy starszych formatach — a czytać
    je ma zarówno `localbench report`, jak i `merge`.
    """
    from localbench.report import console_summary, write_markdown

    def _res(quality):
        return {"meta": {"started": "x", "finished": "y", "layers": ["quality"],
                         "version": "1.0.0", "settings": {}, "host": {}},
                "models": [{"name": "m1", "config": {}, "speed": None, "swe": None,
                            "errors": [], "timings": {}, "quality": quality}]}

    baza = {"ok": True, "pct": 50.0, "score": 1.0, "max": 2.0, "coverage_pct": 100.0,
            "by_domain": {}, "by_category": {}, "by_difficulty": {}}
    warianty = {
        "score tekst": {**baza, "score": "1.0"},
        "coverage tekst": {**baza, "coverage_pct": "100.0"},
        "pct tekst": {**baza, "pct": "45.50"},
        "coding tekst": {**baza, "coding_pct": "33.3", "coding_tasks": 3},
        "pct None": {**baza, "pct": None},
        "domena tekst": {**baza, "by_domain": {"d": {"pct": "20.0", "count": 2, "score": 1.0, "max": 5.0}}},
    }
    for nazwa, q in warianty.items():
        res = _res(q)
        out = tmp_path / f"{nazwa.replace(' ', '_')}.md"
        write_markdown(res, str(out))          # nie może rzucić
        console_summary(res)                   # ani to
        assert out.exists()

    # a wartości liczbowe dalej są sformatowane na 2 miejsca
    res = _res({**baza, "pct": "45.50"})
    tekst = write_markdown(res, str(tmp_path / "ok.md"))
    assert "45.50%" in open(tekst, encoding="utf-8").read()

