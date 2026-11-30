# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=orm-v-migracje-schematu
# verifier_kind=rubric_judge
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
"""orm-v-migracje-schematu — ORM: zmiana modelu wywróciła bazę produkcyjną

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="orm-v-migracje-schematu", domain="orm", level=5,
             tags=["statyczna"],
             title="ORM: zmiana modelu wywróciła bazę produkcyjną",
             prompt=(
                 "Po zmianie w klasach encji narzędzie wygenerowało migrację, która na produkcji "
                 "usunęła kolumnę z danymi. Wyjaśnij, na jakiej podstawie powstaje taka migracja "
                 "i jak ją kontrolować."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["porównan", "porownan", "różnic", "roznic", "stanu", "model", "schemat"],
                 ["usuwan", "usun", "drop", "utrat", "danych", "nieodwracaln", "nieodwracaln"],
                 ["przegląd", "przeglad", "ręczn", "reczn", "popraw", "edytuj", "zatwierdz", "recenzj"],
                 ["kopia", "backup", "prób", "prob", "środowisk", "srodowisk", "przed wdrożeniem", "przed wdrozeniem"],
                 ["zmian", "etap", "dwuetap", "dodaj now", "dodaj nowe", "przenieś dane", "przenies dane", "potem usuń", "potem usun"],
             ]),
             solution=(
                 "Narzędzie generuje migrację, PORÓWNUJĄC aktualny MODEL z zapisanym stanem "
                 "schematu — nie wie, co jest w danych. Brak kolumny w klasie odczytuje jako "
                 "„kolumna zbędna” i generuje USUNIĘCIE, czyli UTRATĘ DANYCH, często "
                 "NIEODWRACALNĄ. Kontrola: (1) każdą migrację PRZEGLĄDAĆ i w razie potrzeby "
                 "POPRAWIĆ ręcznie, zanim zostanie ZATWIERDZONA w repozytorium; (2) testować na "
                 "kopii danych produkcyjnych, nie na pustej bazie; (3) zmiany wprowadzać "
                 "ETAPAMI: najpierw dodać nowe, przenieść dane, dopiero w kolejnym wdrożeniu "
                 "usunąć stare — dzięki temu każde wdrożenie jest odwracalne; (4) mieć KOPIĘ i "
                 "plan wycofania przed wdrożeniem. Reguła: automatyczna migracja jest "
                 "propozycją, nie wyrocznią, a decyzja o usunięciu danych należy do człowieka."
             ),
             expect="Porównanie modelu ze stanem schematu daje drop; przegląd i edycja migracji, zmiany etapami, kopia.")
]


def fill() -> None:
    register(_T)
