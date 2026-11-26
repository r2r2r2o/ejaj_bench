"""v-top-waga-dziewiec — Logika: 9 kul, jedna cięższa, dwa ważenia

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="v-top-waga-dziewiec", domain="logika", difficulty=4,
             title="Logika: 9 kul, jedna cięższa, dwa ważenia",
             prompt=(
                 "Masz 9 identycznych kul; jedna jest cięższa. Waga szalkowa, dwa ważenia. "
                 "Ile kul należy położyć na szalę w PIERWSZYM ważeniu, aby zawsze wskazać cięższą "
                 "po dwóch ważeniach? Podaj liczbę. Format: `Kule: <liczba>`"
             ),
             max_tokens=400,
             evaluator=number_is(3),
             expect="3. Dzielimy na trzy grupy po 3. Pierwsze ważenie: 3 vs 3. Jeśli równe — "
                    "ciężka jest w trzeciej trójce; jeśli nie — w cięższej trójce. Drugie ważenie "
                    "1 vs 1 rozstrzyga. Schemat 3-3-3 to jedyny, który mieści 3^2=9 przypadków.",
             solution="Kule: 3")
]


def fill() -> None:
    register(_T)
