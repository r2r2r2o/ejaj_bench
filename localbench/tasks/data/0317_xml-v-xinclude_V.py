"""xml-v-xinclude — XML: XInclude i granice dokumentu (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="xml-v-xinclude", domain="xml", difficulty=4, tags=["statyczna"],
             title="XML: XInclude i granice dokumentu (very hard)",
             prompt=(
                 "Dokument używa `<xi:include href=\"...\"/>`. Parser tego nie widzi, a walidacja "
                 "przechodzi. Wyjaśnij, na czym polega problem."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['mechanizm xinclude', 'procesor xinclude', 'osobny procesor', 'xinclude'],
                 ['nie jest podstawiana', 'nie jest podstawiane', 'nie podstawia', 'nie jest treścią', 'osobny procesor'],
                 ['xml:base', 'base', 'ścieżk', 'sciezk', 'href'],
                 ['jawnie', 'explicit', 'trzeba włącz', 'trzeba wlacz', 'musi być włączon'],
                 ['ciche pominięcie', 'ciche pominiecie', 'pominięcie', 'pomija', 'nie zgłasza'],
             ]),
             solution=(
                 "`xi:include` to mechanizm XInclude: treść nie jest podstawiana przez parser, bo parser widzi tylko "
                 "ELEMENT `xi:include`, nie jego treść — podstawienie robi osobny procesor XInclude, "
                 "który MUSI być włączony jawnie. Dlatego walidacja XSD przechodzi na „pustym” "
                 "elemencie, choć treść nie została wczytana. Uwaga na ścieżki: `href` jest "
                 "rozwiązywany względem dokumentu (lub `xml:base`), więc błąd ścieżki daje ciche "
                 "pominięcie."
             ),
             expect="XInclude wymaga włączonego procesora; parser widzi tylko element, href względem base.")
]


def fill() -> None:
    register(_T)
