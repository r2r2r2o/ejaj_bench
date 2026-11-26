"""msbuild-v-cel-nakladany — MSBuild: dwa pliki definiują ten sam cel i jeden znika

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="msbuild-v-cel-nakladany", domain="msbuild", difficulty=4,
             tags=["statyczna"],
             title="MSBuild: dwa pliki definiują ten sam cel i jeden znika",
             prompt=(
                 "W dwóch dołączanych plikach zdefiniowano krok o tej samej nazwie, a po "
                 "przebudowie uruchamia się tylko jeden — bez ostrzeżenia. Wyjaśnij regułę i jak "
                 "poprawnie rozszerzyć istniejący krok."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["późniejsz", "pozniejsz", "ostatni", "nadpis", "wygrywa", "zastęp", "zastep"],
                 ["identyfik", "klucz tożsamośc", "klucz tozsamosc", "tożsamośc definicj"],
                 ["zaczep", "beforetargets", "aftertargets", "depends", "dołącz do istniej", "dolacz do istniej"],
                 ["zamiar", "świadom", "swiadom", "jaw", "ostrzeż", "ostrzez", "nazw własn", "nazw wlasn"],
             ]),
             solution=(
                 "Cele mają IDENTYFIKATOR równy NAZWIE: definicja PÓŹNIEJSZA ZASTĘPUJE wcześniejszą "
                 "bez ostrzeżenia, bo pliki są czytane w kolejności, a importy włączane w "
                 "miejscu. Aby ROZSZERZYĆ istniejący cel, nie definiuje się go ponownie, tylko "
                 "podpina się do NIEGO przez ZACZEPY (beforetargets/aftertargets) albo przez "
                 "zależność. Reguła praktyczna: nadawać celom NAZWY WŁASNE, unikalne w "
                 "rozwiązaniu, a jeśli nadpisanie jest ZAMIAREM, robić to ŚWIADOMIE i z "
                 "komentarzem. Warto też włączyć ostrzeżenia o nadpisywanych definicjach, bo "
                 "cisza jest tu najgroźniejsza — kod „nie działa” bez żadnego komunikatu."
             ),
             expect="Późniejsza definicja zastępuje wcześniejszą; rozszerzać przez zaczepy, nazwy własne i świadome nadpisania.")
]


def fill() -> None:
    register(_T)
