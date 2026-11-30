# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cpp-u-gwarancja-wyjatkowa-kontenera
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""cpp-u-gwarancja-wyjatkowa-kontenera — C++: własny kontener a bezpieczeństwo wyjątkowe (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cpp-u-gwarancja-wyjatkowa-kontenera", domain="cpp", level=6,
             tags=["edge"],
             title="C++: własny kontener a bezpieczeństwo wyjątkowe (U)",
             prompt=(
                 "Piszesz szablon kontenera z `push_back` powiększającym bufor. Przy kopiowaniu "
                 "elementu do nowego bufora może polecieć wyjątek. Wyjaśnij, co wtedy wolno "
                 "obiecować użytkownikowi i jak zaimplementować `push_back`, żeby obietnica była "
                 "prawdziwa."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["siln", "strong", "gwarancj", "podstawow", "basic", "nothrow"],
                 ["rollback", "wycof", "cofni", "bez zmian", "niezmienion", "poprzedni stan"],
                 ["move_if_noexcept", "noexcept", "przenoszen", "przenosząc", "przenoszac", "move"],
                 ["nowy bufor", "nowego bufora", "tymczasow", "dopiero potem", "zamian", "swap"],
                 ["wyciek", "zwolnij", "zwolnic", "posprząt", "posprzat", "destruktor"],
             ]),
             solution=(
                 "Do wyboru są dwie Gwarancje: PODSTAWOWA (kontener pozostaje poprawny, ale stan "
                 "jest nieokreślony) i SILNA (strong — po wyjątku stan jest dokładnie taki jak "
                 "przed wywołaniem, czyli ROLLBACK bez śladu). `push_back` może dawać silną pod "
                 "warunkiem, że zamiana buforów jest nieawaryjna. Implementacja: NOWY BUFOR "
                 "przygotowujemy osobno i kopiujemy do niego elementy; jeśli kopiowanie rzuci, "
                 "zwalniamy TYMCZASOWY bufor i stary zostaje nietknięty — kluczowe, że ZAMIANA "
                 "(`swap`) następuje DOPIERO POTEM, a `swap` wskaźników nie rzuca. Gdy typ ma "
                 "przenoszenie `NOEXCEPT` (albo kopiowanie jest niedostępne), używamy "
                 "`std::move_if_noexcept`: przenoszenie nie rzuci, więc silna gwarancja jest "
                 "osiągalna taniej. Uwaga na WYCIEK: jeśli konstrukcja elementu rzuci w połowie, "
                 "destruktor musi zwolnić już utworzone obiekty — dlatego nosi się je w "
                 "inteligentnych wskaźnikach, nie w gołej tablicy. Granica: typ TYLKO z "
                 "rzucającym kopiowaniem i rzutującym przenoszeniem (MOVE bez NOEXCEPT) nie "
                 "daje silnej gwarancji przy PRZENOSZENIU (move_if_noexcept wybierze MOVE, a "
                 "porzucone źródło po częściowym przeniesieniu psuje ROLLBACK) — wtedy uczciwie "
                 "obiecać co najwyżej gwarancję PODSTAWOWĄ albo wymagać kopiowalności."
             ),
             expect="""Silna gwarancja = rollback; buduj nowy bufor, swap na końcu; move_if_noexcept dla noexcept; sprzątanie przy wyjątku.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wyciek, zwolnij, zwolnic, posprząt, posprzat, destruktor.""")
]


def fill() -> None:
    register(_T)
