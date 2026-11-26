"""debug-v-blokada-zakleszczenie — Debug: aplikacja zawiesza się losowo (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="debug-v-blokada-zakleszczenie", domain="debug", difficulty=4, tags=["statyczna"],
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
