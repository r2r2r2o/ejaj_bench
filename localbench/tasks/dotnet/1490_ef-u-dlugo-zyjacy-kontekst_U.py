# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ef-u-dlugo-zyjacy-kontekst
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
"""ef-u-dlugo-zyjacy-kontekst — EF Core: kontekst żyjący przez cały proces (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ef-u-dlugo-zyjacy-kontekst", domain="entityframework", level=6,
             tags=["statyczna"],
             title="EF Core: kontekst żyjący przez cały proces (U)",
             prompt=(
                 "W aplikacji webowej kontekst `DbContext` jest rejestrowany jako singleton i "
                 "współdzielony przez wszystkie żądania. Działa na małym ruchu, ale przy "
                 "obciążeniu pojawiają się błędy o współbieżnym użyciu, stare dane i wycieki "
                 "pamięci. Wyjaśnij wszystkie trzy objawy i podaj właściwy cykl życia."
             ),
             max_tokens=1200,
             evaluator=must_have([
                 # treść zawiera „współbieżnym", „stare dane" i „wycieki" — punkt musi
                 # wymagać nazwy mechanizmu i cyklu życia, nie powtórzenia objawów
                 ["thread-safe", "thread safe", "nie jest bezpieczn", "wielowątkow", "wielowatkow",
                  "jeden kontekst na wąt", "jeden kontekst na wat"],
                 ["scoped", "na żądanie", "na zadanie", "per request", "per-request"],
                 ["identity map", "tracking", "śledzen", "sledzen", "change tracker", "changetracker"],
                 ["referencj", "trzyma encj", "trzyma obiekt", "rośnie w pamięci", "rosnie w pamieci",
                  "nie zwalnia", "nigdy nie jest zwalnian"],
                 ["asnotracking", "nowy kontekst", "śwież", "swiez", "odśwież", "odswiez", "refresh"],
             ]),
             solution=(
                 "`DbContext` NIE JEST THREAD-SAFE i nie jest przeznaczony do współdzielenia — trzy "
                 "objawy mają jedną przyczynę. (1) Współbieżne użycie: dwa żądania jednocześnie "
                 "wołają ten sam kontekst i dostają błąd o równoległej operacji. (2) Stare dane: "
                 "kontekst trzyma TRACKING (identity map) i zwraca ZAPAMIĘTANE instancje, więc "
                 "zmiany zrobione przez innych nie są widoczne, a obiekty rosną w pamięci. "
                 "(3) Wyciek: kontekst TRZYMA referencje do encji iChangeTrackera, więc pamięć "
                 "ROŚNIE przez cały proces i nigdy nie jest zwalniana. Właściwy cykl życia: "
                 "SCOPED — jeden kontekst NA ŻĄDANIE, tworzony i zwalniany w `using` (albo przez "
                 "DI), krótko, tylko wokół jednej jednostki pracy. Dla zadań w tle i operacji "
                 "długich: osobny kontekst na porcję pracy, nigdy singleton. Jeśli dane muszą być "
                 "świeże, użyć `AsNoTracking` przy odczycie albo utworzyć nowy kontekst."
             ),
             expect="""DbContext nie jest thread-safe, trzyma tracking i referencje → błędy współbieżności, stare dane, wyciek; cykl życia scoped na żądanie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: asnotracking, nowy kontekst, śwież, swiez, odśwież, odswiez, refresh.""")
]


def fill() -> None:
    register(_T)
