"""orm-v-transakcja-i-zapis — ORM: zmiany częściowo zapisane po błędzie

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="orm-v-transakcja-i-zapis", domain="orm", difficulty=4,
             tags=["statyczna"],
             title="ORM: zmiany częściowo zapisane po błędzie",
             prompt=(
                 "Operacja modyfikuje kilka encji; po błędzie w połowie część zmian została w "
                 "bazie. Wyjaśnij, jak wyznaczyć granicę transakcji i kiedy zapis następuje "
                 "wcześniej, niż się wydaje."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["zatwierdzen", "commit", "rollback", "wycofan", "granica transakcji", "granice transakcji"],
                 ["flush", "wysyłk", "wysylk", "bufor", "automatyczn"],
                 ["jednostka pracy", "unit of work", "kontekst", "zakres", "jeden", "całośc", "calosc"],
                 ["błąd", "blad", "wyjątek", "wyjatek", "przerw", "obsłuż", "obsluz", "atomow"],
             ]),
             solution=(
                 "Granicą transakcji jest ZAKRES, w którym zmiany są gromadzone i zatwierdzane "
                 "RAZEM (jednostka pracy). Jeśli logika modyfikuje encje i w środku wykonuje "
                 "operację, która wymusza ZAPIS (flush) — albo sama kończy transakcję — to część "
                 "zmian idzie do bazy WCZEŚNIEJ, a błąd później nie cofa tego, co już wysłane. "
                 "Dlatego: (1) jedna granica transakcji na operację biznesową, ATGMOWO; (2) nie "
                 "mieszać operacji zapisujących z odczytami, które wymuszają opróżnienie bufora, "
                 "jeśli to nie jest konieczne; (3) BŁĄD obsłużony w środku nie może być "
                 "połknięty — jeśli transakcja ma się wycofać, wyjątek musi dojść do granicy; "
                 "(4) przy operacjach wieloetapowych rozważyć rozbicie na kilka transakcji z "
                 "kompensacją i świadomą zgodą na stan pośredni. Wniosek: „zapisuję na końcu” "
                 "jest prawdą tylko wtedy, gdy nikt w środku nie wymusi opróżnienia bufora."
             ),
             expect="Granica jednostki pracy i atomowość; flush w środku wysyła część zmian, więc jedna transakcja na operację.")
]


def fill() -> None:
    register(_T)
