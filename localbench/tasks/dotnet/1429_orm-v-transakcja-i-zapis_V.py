# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=orm-v-transakcja-i-zapis
# verifier_kind=consistency
# execution_requirement=none
# capability_group=bazy_orm
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""orm-v-transakcja-i-zapis — ORM: zmiany częściowo zapisane po błędzie

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="orm-v-transakcja-i-zapis", domain="orm", level=5,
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
