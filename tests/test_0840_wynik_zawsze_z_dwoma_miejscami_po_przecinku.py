"""test_0840_wynik_zawsze_z_dwoma_miejscami_po_przecinku — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wynik_zawsze_z_dwoma_miejscami_po_przecinku(capsys):
    """Każdy wynik procentowy pokazywany użytkownikowi ma DWA miejsca.

    Powód: przy jednym miejscu znika różnica między 66,67% a 66,70%, a przy
    zaokrągleniu do liczby całkowitej 99,6% wygląda jak komplet punktów.
    Test przechodzi przez wszystkie miejsca, w których wynik trafia do oka:
    wiersz postępu, linia domykająca, podsumowanie przebiegu i raport.
    """
    import re as _re

    from localbench.quality import _print_run_summary, _progress_line, score_pct, summarize
    from localbench.report import _bar, write_markdown

    class _T:
        key = "x"
        domain = "logika"
        level = 3

    def _procenty(tekst: str) -> list[str]:
        # „± 75%” w kolumnie `test` to NIE wynik modelu: to ocena zadania
        # w procentach całkowitych i tak ma zostać. Interesują nas kolumny
        # wynikowe — te z kropką dziesiętną.
        return _re.findall(r"\d+\.\d+%|\d+%", tekst)

    # 1) kolumna „wynik śr”: 2/3 to 66.67%, nie 66.70% ani 67%
    rec = {"key": "x", "domain": "logika", "level": 3, "difficulty": 3,
           "score": 2 / 3, "decode_tps": 10.0, "tokens_out": 10, "wall_s": 1.0}
    _progress_line(1, 1, _T(), [rec], 1.0, 0.0, last=rec)
    out = capsys.readouterr().out
    assert "66.67%" in out, out
    assert score_pct([rec]) == 66.67

    # 2) linia domykająca i podsumowanie — ta sama liczba, dwa miejsca
    recs = [dict(rec, key=f"z{i}", score=s) for i, s in enumerate((1.0, 1.0, 0.0))]
    _progress_line(4, 3, None, recs, 4.0, 0.0, last=None)
    out = capsys.readouterr().out
    assert "66.67%" in out, out

    _print_run_summary(recs, 12.0)
    out = capsys.readouterr().out
    assert "Ocena (wazona):   66.67%" in out, out
    for liczba in _procenty(out):
        assert "." in liczba and len(liczba.split(".")[1].rstrip("%")) == 2, \
            f"wynik bez dwóch miejsc: {liczba} w {out!r}"

    # 3) podsumowanie w strukturze i raport markdown
    assert summarize(recs)["pct"] == 66.67

    assert _bar(33.333) == "███······· 33.33%"
    write_markdown({"models": [{"name": "m", "quality": summarize(recs), "speed": {}, "timings": {}}]},
                   "/tmp/_t.md")
    md = open("/tmp/_t.md", encoding="utf-8").read()
    assert "66.67%" in md and "66.7%" not in md and "67%" not in md.replace("66.67%", ""), md

