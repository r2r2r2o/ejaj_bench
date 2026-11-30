# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kt-u-singleton-stan-globalny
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
"""kt-u-singleton-stan-globalny — Kotlin: obiekt globalny miesza dane między testami i wątkami

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kt-u-singleton-stan-globalny", domain="kotlin", level=6,
             title="Kotlin: obiekt globalny miesza dane między testami i wątkami",
             prompt=(
                 "Aplikacja ma jeden globalny obiekt trzymający konfigurację i kolejkę zadań. "
                 "Testy przechodzą pojedynczo, a w zestawie zawodzą; w produkcji dane migoczą. "
                 "Opisz problem i strategię zastąpienia tego wzorca."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["stan globaln", "globaln", "współdzielon", "wspoldzielon", "jedna instancja", "wspólny obiekt"],
                 ["test", "kolejnoś", "kolejnosc", "zależnoś", "zaleznos", "przeciek", "wyciek", "izolacj"],
                 ["wstrzykiwan", "iniekcj", "wstrzyknięc", "wstrzykniec", "zależnośc", "zaleznosc", "konstruktor", "parametr"],
                 ["wyścig", "wyscig", "wątk", "watek", "synchroniczn", "blokad", "atomow", "thread safe"],
                 ["cykl", "zakres", "zasięg", "zasieg", "na żądanie", "na zadanie", "kontekst"],
             ]),
             solution=(
                 "Globalny obiekt to STAN WSPÓŁDZIELONY: żyje przez cały czas procesu i jest "
                 "widoczny dla wszystkich. Konsekwencje: (1) TESTY przeciekają między sobą — "
                 "kolejność uruchamiania zmienia wynik, bo jeden test zostawia dane dla "
                 "następnego; (2) w WĄTKACH dochodzi WYŚCIG na polach, więc dane MIGOCZĄ bez "
                 "synchronizacji; (3) nie da się podmienić implementacji na czas testu. "
                 "Strategia: WSTRZYKIWANIE zależności przez KONSTRUKTOR/PARAMETR, a cykl życia "
                 "obiektu dopasowany do ZAKRESU (na żądanie, na sesję, na aplikację) — wtedy "
                 "izolacja jest naturalna. Tam, gdzie globalny dostęp jest wygodny, stosować "
                 "odczyt niezmiennej konfiguracji (bez mutacji) i zostawić jeden punkt "
                 "inicjalizacji; stan mutowalny przenieść do obiektu o krótkim cyklu życia. "
                 "Jeśli współdzielenie jest konieczne — pola ATOMOWE albo BLOKADA, ale to "
                 "lekarstwo, nie projekt."
             ),
             expect="Stan globalny przecieka między testami i daje wyścigi; wstrzykiwanie zależności i cykl życia.")
]


def fill() -> None:
    register(_T)
