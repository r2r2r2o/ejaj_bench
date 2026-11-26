"""aws-v-lambda-zimny-start — AWS: Lambda wolna tylko czasem (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="aws-v-lambda-zimny-start", domain="aws", difficulty=4, tags=["statyczna"],
             title="AWS: Lambda wolna tylko czasem (very hard)",
             prompt=(
                 "Funkcja Lambda działa szybko w testach, ale użytkownicy skarżą się na 3-sekundowe "
                 "opóźnienia. Co odpowiada za te skoki i jak je ograniczyć?"
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["zimny start", "zimnego startu", "cold start"],
                 ["inicjalizacj", "inicjalizacji", "konstruktor", "import", "laduje", "ładowanie"],
                 ["provisioned concurrency", "provisioned", "rezerwowa współbieżność", "warm", "podgrzew"],
                 ["vpc", "eni", "sieci", "podsiec", "podsiec"],
                 ["pamięć", "pamiec", "cpu", "dłuższy", "dluższy", "więcej mocy"],
             ]),
             solution=(
                 "To ZIMNY START: nowa instancja środowiska musi zainicjalizować runtime, więc "
                 "koszt to import modułów, tworzenie klientów i — jeśli funkcja jest w VPC — "
                 "podłączenie ENI. Skoki pojawiają się przy skalowaniu i po bezczynności, nie w "
                 "teście. Łagodzenie: provisioned concurrency (utrzymuje podgrzane środowiska), "
                 "inicjalizacja poza handlerem, więcej pamięci (proporcjonalnie więcej CPU) i "
                 "unikanie VPC, gdy nie jest potrzebne."
             ),
             expect="Zimny start (init + ENI w VPC); leczy provisioned concurrency i init poza handlerem.")
]


def fill() -> None:
    register(_T)
