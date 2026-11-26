"""linux-u-ogon-potoku — Linux: potok kończy się przedwcześnie

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="linux-u-ogon-potoku", domain="linux", difficulty=5,
             title="Linux: potok kończy się przedwcześnie",
             prompt=(
                 "W długim potoku z narzędziem do stronicowania proces producenta kończy się "
                 "kodem błędu, choć dane są poprawne. Wyjaśnij i podaj rozwiązania."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["sigpipe", "13", "sygnał"],
                 ["zamkn", "nie czyta", "skończył czytanie"],
                 ["pipefail", "kod wyjścia", "status"],
                 ["head", "stronicowanie", "pager", "less"],
                 ["ignoruj", "trap", "obsłuż", "zignoruj"],
                 ["buforowan", "flush", "bufor"],
             ]),
             solution=(
                 "To SIGPIPE (sygnał numer 13): druga strona potoku — `head`, `less` albo inny "
                 "PAGER — ZAMKNĄŁ wejście, bo przeczytał tyle, ile chciał, a producent dalej pisze. "
                 "Zapis do zamkniętego potoku kończy proces, a kod wyjścia wygląda jak awaria. "
                 "Dodatkowo `pipefail` sprawia, że status całego potoku bierze pod uwagę każdy "
                 "element, więc „błąd” się uwidacznia. Rozwiązania: IGNOROWAĆ SIGPIPE w producencie "
                 "przez `trap` albo zrezygnować z `pipefail` dla tej konkretnej linii; w skryptach "
                 "używać `head -n` zamiast czytania całości. Osobna sprawa to BUFOROWANIE — bez "
                 "`unbuffer`/`stdbuf` dane i tak lecą porcjami, więc przerwanie widać później."
             ),
             expect="SIGPIPE gdy pager zamyka wejście; pipefail to uwidacznia; trap/stdbuf.")
]


def fill() -> None:
    register(_T)
