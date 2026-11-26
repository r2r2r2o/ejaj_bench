"""test_0905_csv_odpowiedzi_nie_wykonuje_formul_excela — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_csv_odpowiedzi_nie_wykonuje_formul_excela():
    """Wada #56: CSV „do Excela” wykonywał treść dostarczoną przez model.

    Plik `<przebieg>-szczegoly.csv` jest reklamowany jako „do Excela / pandas”,
    a pole `answer` to surowa odpowiedź modelu — czyli dane z zewnątrz.
    Zmierzone (przed naprawą), odpowiedź `=HYPERLINK("http://evil","klik")`
    lądowała w komórce dosłownie i Excel wykonywał formułę po otwarciu pliku
    (CSV injection: link, `+1+1`, `@SUM(...)`).

    Poprawka nie może zepsuć danych: „-2”, „+3.5” i zwykły tekst zostają bez
    zmian (apostrof zamieniłby liczbę w TEKST, czyli zepsuł plik do analizy).
    """
    import csv
    import os
    import sys
    import tempfile

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.answers_report import write_csv

    odpowiedzi = ['=HYPERLINK("http://evil","klik")', "+1+1", "@SUM(A1)", "-2", "+3.5",
                  "zwykla odpowiedz 3.5", "-2 pkt"]
    dane = {"meta": {}, "models": [{"name": "m", "quality": {"tasks": [
        {"key": f"k{i}", "domain": "d", "title": "t", "difficulty": 3,
         "score": 1.0, "detail": "ok", "answer": a}
        for i, a in enumerate(odpowiedzi)]}, "errors": []}]}
    out = os.path.join(tempfile.mkdtemp(), "x.csv")
    write_csv(dane, out)
    with open(out, encoding="utf-8-sig", newline="") as fh:
        komorki = [r["answer"] for r in csv.DictReader(fh, delimiter=";")]

    # strona WADY: nic, co zaczyna się od znaku formuły, nie może zostać bez osłony
    for i in (0, 1, 2):
        assert komorki[i].startswith("'"), f"formuła bez osłony: {komorki[i]!r}"
    assert komorki[0].startswith("'=HYPERLINK")

    # strona NAPRAWY: liczby i tekst bez zmian (żadnego apostrofu)
    assert komorki[3] == "-2", komorki[3]
    assert komorki[4] == "+3.5", komorki[4]
    assert komorki[5] == "zwykla odpowiedz 3.5"
    assert komorki[6].startswith("'")

