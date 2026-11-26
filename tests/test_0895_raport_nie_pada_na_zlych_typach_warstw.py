"""test_0895_raport_nie_pada_na_zlych_typach_warstw — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_raport_nie_pada_na_zlych_typach_warstw(tmp_path):
    """Wada #47: raport wywracał się na wartościach, które sam umie czytać.

    Zmierzone (przed naprawą), plik wynikowy pisany ręcznie / po uszkodzonym merge:

        {"quality": "to nie obiekt"}            -> AttributeError: 'str' object has no attribute 'get'
        {"swe": {"pct": "45,5"}}                -> TypeError: '>' not supported between 'float' and 'str'
        {"quality": {"coverage_pct": "abc"}}    -> ValueError: could not convert string to float

    Każdy z tych plików dawał rc=1 i surowy traceback z wnętrza raportu, mimo że
    `_fmt` i `_liczba` w tym samym module obsługują tekstowe liczby. Raport ma
    się wygenerować, a zła wartość ma zostać pominięta (nie: wygrać ranking).
    """
    import sys
    import os

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.report import console_summary, winner, write_markdown

    def _raport(models: list[dict]) -> str:
        out = tmp_path / "r.md"
        write_markdown({"meta": {}, "models": models}, str(out))
        return out.read_text(encoding="utf-8")

    # 1) warstwa złego typu — ma być POMINIĘTA, raport ma powstać
    tekst = _raport([{"name": "m", "quality": "to nie obiekt", "errors": []}])
    assert "Wydajność" in tekst

    # 2) `pct` jako tekst: "45,5" to 45,5 — NIE może wygrać leksykalnie z "9.0"
    tekst = _raport([
        {"name": "gorszy", "quality": {"pct": 10.0, "tasks": []},
         "swe": {"pct": "45,5", "solved": 4, "total": 5}, "errors": []},
        {"name": "lepszy", "quality": {"pct": 20.0, "tasks": []},
         "swe": {"pct": 90.0, "solved": 9, "total": 10}, "errors": []},
    ])
    wiersz = [ln for ln in tekst.splitlines() if "mini-SWE (kod agentowy)" in ln][0]
    assert "`lepszy`" in wiersz, f"tekstowa liczba wygrała ranking: {wiersz}"

    # 3) `coverage_pct: "abc"` nie może wywrócić wyboru najlepszego modelu
    assert winner([{"name": "A", "quality": {"pct": 10.0, "coverage_pct": "abc"}},
                   {"name": "B", "quality": {"pct": 20.0, "coverage_pct": 100.0}}],
                  "quality")["name"] == "B"

    # 4) tabela konsoli też musi przetrwać te same dane
    assert console_summary({"models": [{"name": "m", "quality": {"pct": "10,5", "tasks": []},
                                        "errors": []}]})

