# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=debug-v-blokada-zakleszczenie
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""debug-v-blokada-zakleszczenie — Debug: aplikacja zawiesza się losowo (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="debug-v-blokada-zakleszczenie", domain="debug", level=5, tags=["statyczna"],
             title="Debug: aplikacja zawiesza się losowo (very hard)",
             prompt=(
                 "Serwer przestaje odpowiadać na kilka sekund i wraca do normy. W logach brak "
                 "błędów. Jakie hipotezy i jak je potwierdzić?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["zakleszcz", "deadlock", "deadlock", "blokad", "lock", "mutex"],
                 ["pula", "pool", "wątków", "watkow", "thread", "wyczerpan", "starvation", "głodzenie"],
                 ["dump", "zrzut", "stack", "stos", "profil", "sampler", "traces"],
                 ["sieć", "siec", "timeout", "połączen", "polaczen", "dns", "baza"],
                 ["gc", "odśmiec", "odsmiec", "pauz", "stop-the-world"],
                 ["metryk", "reprodukcj", "obciążeniow", "obciazeniow", "load test", "wąskie gardło", "waskie gardlo"],
             ]),
             solution=(
                 "Hipotezy: ZAKLESZCZENIE na blokadach (deadlock/contention), wyczerpanie PULI "
                 "WĄTKÓW (starvation), wolne zależności (SIEĆ/BAZA/timeout), pauzy GC. "
                 "Potwierdzenie: ZRZUT stosów (dump/stack traces) w momencie zawieszenia pokaże, "
                 "gdzie wątki czekają; profiler/sampler wskaże wąskie gardło. Do tego METRYKI "
                 "(czas odpowiedzi, kolejka, użycie puli). Dopiero potem REPRODUKCJA testem "
                 "OBCIĄŻENIOWYM — bez tego każda poprawka jest zgadywaniem."
             ),
             expect="Deadlock/starvation/sieć/GC; potwierdź dumpem stosów i reprodukcją pod obciążeniem.")
]


def fill() -> None:
    register(_T)
