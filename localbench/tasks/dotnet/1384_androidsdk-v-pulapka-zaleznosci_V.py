"""androidsdk-v-pulapka-zaleznosci — Android SDK: konflikt wersji bibliotek

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-v-pulapka-zaleznosci", domain="androidsdk", difficulty=4,
             tags=["statyczna"],
             title="Android SDK: konflikt wersji bibliotek",
             prompt=(
                 "Po dodaniu biblioteki build przestaje się kompilować z błędem o niekompatybilnej "
                 "klasie, choć każda zależność osobno działa. Wyjaśnij mechanizm i dwa sposoby "
                 "naprawy."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["tranzytywn", "tranzytyw", "przechodn", "pośredni", "posredni"],
                 ["wersj", "version", "konflikt", "podmian", "nadpis"],
                 ["bom", "platform", "constraint", "resolutionstrategy", "force"],
                 ["drzew", "dependencies", "dependencyinsight", "raport zależn"],
                 ["api", "abi", "binarn", "niekompatybiln"],
             ]),
             solution=(
                 "Biblioteki ciągną ZALEŻNOŚCI TRANZYTYWNE, więc dwie różne wersje tej samej "
                 "biblioteki trafiają na classpath i Gradle wybiera najwyższą — co nie zawsze jest "
                 "kompatybilne BINARNIE. Diagnoza: DRZEWO ZALEŻNOŚCI (dependencies, dependencyInsight). "
                 "Naprawa pierwsza: BOM/platforma albo CONSTRAINT wymuszający wspólną wersję. "
                 "Druga: RESOLUTIONSTRATEGY/FORCE na konkretną wersję, gdy biblioteka wymaga "
                 "dokładnie jej. Trzecia: wykluczenie kolidującej zależności TRANZYTYWNEJ."
             ),
             expect="Zależności tranzytywne i wybór najwyższej wersji; BOM/constraint albo force.")
]


def fill() -> None:
    register(_T)
