"""docker-h-zdrowie-kontenera — Docker: HEALTHCHECK a start aplikacji (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-h-zdrowie-kontenera", domain="docker", difficulty=3, tags=["edge", "statyczna"],
             title="Docker: HEALTHCHECK a start aplikacji (hard)",
             prompt=(
                 "Kontener jest oznaczony jako `unhealthy`, choć aplikacja odpowiada. Co zwykle jest "
                 "przyczyną i jak to poprawić?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["interval", "timeout", "retries", "start-period", "start period", "okres"],
                 ["start-period", "startup", "rozruch", "startuje", "wolno startuje", "długi start"],
                 ["curl", "wget", "brak w obrazie", "nie ma w obrazie", "sprawdza", "probe"],
                 ["healthcheck", "health check", "sonda", "probe"],
             ]),
             solution=(
                 "Najczęściej za krótki `start-period` albo zbyt mały `retries`/`interval` — "
                 "aplikacja startuje dłużej niż sonda czeka, więc HEALTHCHECK zgłasza porażkę, "
                 "zanim serwer wstanie. Druga częsta przyczyna: polecenie sondy (`curl`, `wget`) "
                 "nie istnieje w obrazie (np. distroless/slim) i zawsze zwraca błąd. Poprawka: "
                 "ustawić `start-period` na czas rozruchu, zwiększyć `retries`, użyć sondy dostępnej "
                 "w obrazie."
             ),
             expect="Za krótki start-period/retries albo brak curl/wget w obrazie.")
]


def fill() -> None:
    register(_T)
