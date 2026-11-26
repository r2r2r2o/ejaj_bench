"""cs-h-string-vs-rozmiar — C#: `Length` a liczba znaków (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="cs-h-string-vs-rozmiar", domain="csharp", difficulty=3, tags=["edge", "statyczna"],
             title="C#: `Length` a liczba znaków (hard)",
             prompt=(
                 "Walidacja odrzuca tekst z emoji, bo `tekst.Length` jest większe niż limit, "
                 "choć użytkownik widzi krótki tekst. Wyjaśnij przyczynę i poprawne rozwiązanie."
             ),
             max_tokens=500,
             # F0513: Rune liczy skalary Unicode, nie widoczne znaki — złożone
             # emoji to kilka runów w jednym grafemie. Tylko StringInfo/grafemy.
             evaluator=reject_specific_claim(must_have([
                 ["utf-16", "utf16", "jednostk", "code unit", "16 bit"],
                 ["surrogat", "parę zastępczą", "pare zastepcza", "poza bmp"],
                 ["graphem", "grapheme", "element graficzn", "StringInfo", "text element"],
                 ["StringInfo", "GetTextElementEnumerator", "StringInfo.LengthInTextElements"],
             ]), ["licząc runy", "liczac runy", "policz runy", "wyliczyć runy",
                   "Rune to jeden znak", "każdy Rune to"]),
             solution=(
                 "`string.Length` liczy JEDNOSTKI UTF-16 (code units), nie znaki widoczne dla "
                 "użytkownika. Znak spoza BMP (np. emoji) zajmuje parę SURROGATÓW, czyli dwa "
                 "`char`. Poprawnie liczyć ELEMENTY GRAFICZNE: `StringInfo."
                 "LengthInTextElements` albo `GetTextElementEnumerator`. Samo liczenie runów "
                 "(`Rune`) NIE wystarcza — run to skalar Unicode, a jeden GRAPHEME (np. emoji "
                 "z modyfikatorem tonu skóry) składa się z kilku runów."
             ),
             expect="Length liczy jednostki UTF-16; emoji to surogaty. Licz graphemy przez StringInfo.")
]


def fill() -> None:
    register(_T)
