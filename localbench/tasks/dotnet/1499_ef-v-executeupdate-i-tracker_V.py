# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ef-v-executeupdate-i-tracker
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
"""ef-v-executeupdate-i-tracker — EF Core: ExecuteUpdate zmienił bazę, a aplikacja widzi stare dane (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ef-v-executeupdate-i-tracker", domain="entityframework",
             level=5, tags=["statyczna"],
             title="EF Core: ExecuteUpdate zmienił bazę, a aplikacja widzi stare dane (V)",
             prompt=(
                 "Kod masowo aktualizuje encje przez `ExecuteUpdate`, a następnie odczytuje je z "
                 "kontekstu i dostaje stare wartości. W bazie dane są nowe. Zespół oskarża EF "
                 "Core o „gubienie zmian”. Wyjaśnij, co się dzieje, i podaj dwie poprawki."
             ),
             max_tokens=1000,
             # F0409: zapytanie CZYTNIKA wykonuje SQL, ale fixup zwraca TĘ SAMĄ
             # instancję; sam osobny kontekst PISARZA nie wystarcza (g6).
             evaluator=must_have([
                 ["śledzon", "sledzon", "tracker", "change tracker", "pamięci podręcznej",
                  "pamieci podrecznej", "identity map"],
                 ["executeupdate", "execute update", "bulk", "nie aktualizuje śledzon",
                  "nie odświeża śledzon", "nie odswieza sledzon"],
                 ["śwież", "swiez", "odczytaj ponownie", "ponowny odczyt", "reload", "odśwież",
                  "odswiez"],
                 ["asnotracking", "nottracking", "bez śledzenia", "bez sledzenia"],
                 ["kontekst", "nowy kontekst", "nowy obiekt dbcontext", "oddzielny kontekst",
                  "krótki czas życia", "krotki czas zycia"],
                 ["pisarza nie wystarcza", "nie wystarcza", "czytającego", "czytajacego",
                  "tę samą instancję", "te sama instancje", "same instance", "fixup",
                  "wykonuje sql"],
             ]),
             solution=(
                 "`ExecuteUpdate` wykonuje UPDATE bezpośrednio w bazie, Z POMINIĘCIEM CHANGE "
                 "TRACKERA — nie dotyka encji już ŚLEDZONYCH w kontekście. Śledzące zapytanie "
                 "CZYTNIKA wykonuje SQL, ale fixup zwraca TĘ SAMĄ instancję ze starymi "
                 "właściwościami (identity map) — sam osobny kontekst PISARZA NIE WYSTARCZA, "
                 "bo problem leży po stronie CZYTAJĄCEGO kontekstu, nie piszącego. EF nic nie "
                 "zgubił — po prostu nie ma powodu, żeby wiedzieć, że ktoś zmienił wiersze "
                 "poza nim. Poprawki: (1) ŚWIEŻY odczyt — `ExecuteUpdate` PRZED wczytaniem "
                 "encji do kontekstu, a odczyt nowym kontekstem albo bez śledzenia "
                 "(`AsNoTracking`), wtedy nie ma kopii do odświeżania; (2) jeśli encje muszą "
                 "zostać w kontekście, jawnie je ODŚWIEŻYĆ (`Reload`). Reguła ogólna: kontekst "
                 "EF to jednostka pracy z pamięcią, a nie widok na bazę — każda operacja "
                 "omijająca trackera (ExecuteUpdate, ExecuteDelete, zapytanie SQL, wywołanie "
                 "procedury) wymaga świadomej decyzji, co zrobić ze śledzonym stanem."
             ),
             expect="ExecuteUpdate omija trackera; zapytanie czytelnika zwraca tę samą instancję "
                    "(fixup). Świeży odczyt/AsNoTracking albo Reload; sam osobny kontekst "
                    "pisarza nie wystarcza.")
]


def fill() -> None:
    register(_T)
