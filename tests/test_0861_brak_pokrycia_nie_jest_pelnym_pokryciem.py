"""test_0861_brak_pokrycia_nie_jest_pelnym_pokryciem — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_brak_pokrycia_nie_jest_pelnym_pokryciem(tmp_path):
    """`coverage_pct is None` znaczy „nie wiem", a raport pokazywał „100.00%".

    Wada zmierzona: warunek `coverage_pct is not None and < 100` wstawiał
    sztywne **„100.00%"** także wtedy, gdy pola w ogóle nie było. Model, którego
    zadania oceniono na 33,33%, w tabeli miał Pokrycie = 100.00%, a obok
    „✅" w kolumnie Status — czyli wyglądał na komplet i bezbłędny.

    Ten sam błąd siedział w `winner()`: `(coverage_pct or 100.0) >= 90.0`
    sprawiało, że przebieg BEZ informacji o pokryciu trafiał do „pełnych"
    i mógł wygrać z przebiegiem jawnie oznaczonym jako niepełny (40%).
    """
    import json
    import os
    import subprocess
    import sys

    from localbench.report import winner

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    zad = [{"key": f"t{i}", "domain": "math", "difficulty": 2, "level": 2,
            "score": [1.0, 0.5, 0.0][i % 3], "error": False, "detail": "ok"}
           for i in range(9)]

    def _raport(nazwa: str, quality: dict) -> str:
        plik = tmp_path / f"{nazwa}.json"
        plik.write_text(json.dumps({"meta": {"stamp": "t"},
                                    "models": [{"name": "m", "quality": quality, "swe": {}}]}),
                        encoding="utf-8")
        out = tmp_path / f"{nazwa}.md"
        subprocess.run([sys.executable, "-m", "localbench", "report", str(plik), "--out", str(out)],
                       capture_output=True, text=True, cwd=root)
        return out.read_text(encoding="utf-8")

    # 1) brak pola pokrycia -> „—", nie „100.00%"
    tresc = _raport("bez", {"tasks": zad})
    assert "100.00%" not in tresc, "brak danych pokazany jako 100%"

    # 2) jawna wartość ma się pokazać
    for wartosc, oczekiwane in ((60.0, "60.00%"), (100.0, "100.00%"), (0.0, "0.00%")):
        assert oczekiwane in _raport(f"c{int(wartosc)}", {"tasks": zad, "coverage_pct": wartosc})

    # 3) `winner` nie może traktować braku pokrycia jako pełnego
    pelny = {"name": "pelny", "quality": {"pct": 90.0, "coverage_pct": 95.0}}
    brak = {"name": "brak", "quality": {"pct": 95.0}}
    niepelny = {"name": "niepelny", "quality": {"pct": 99.0, "coverage_pct": 40.0}}
    assert winner([pelny, niepelny], "quality")["name"] == "pelny"
    wybrany = winner([brak, niepelny], "quality")
    assert wybrany["name"] != "brak", "przebieg bez danych o pokryciu wygrał z pełnym obrazem"

