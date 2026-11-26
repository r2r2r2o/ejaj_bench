"""tool-u-obrazy-architektura — Narzędzia: obraz działa lokalnie, a nie na serwerze

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="tool-u-obrazy-architektura", domain="narzedzia", difficulty=5,
             title="Narzędzia: obraz działa lokalnie, a nie na serwerze",
             prompt=(
                 "Ten sam obraz uruchomiony na laptopie działa, a na maszynie produkcyjnej kończy "
                 "się natychmiastowym błędem. Opisz prawdopodobne przyczyny i plan weryfikacji."
             ),
             max_tokens=1300,
             evaluator=must_have([
                 ["architektur", "platform", "x86", "arm"],
                 ["tag", "latest", "niedeterministycz", "inny obraz"],
                 ["zależn", "bibliotek", "natywn", "glibc"],
                 ["użytkownik", "root", "uid", "uprawnieni"],
                 ["konfiguracj", "sekret", "zmienna", "wolumen"],
                 ["log", "dziennik", "zdarzeni", "inspekcj"],
             ]),
             solution=(
                 "Trzy klasy przyczyn. Pierwsza: ARCHITEKTURA — obraz zbudowany pod jedną platformę "
                 "nie uruchomi się pod inną, a objawem bywa natychmiastowy błąd formatu. Druga: "
                 "NIEDETERMINISTYCZNY tag (np. `latest`) sprawia, że na serwerze leży zupełnie inny "
                 "obraz niż lokalnie, więc różnią się wersje BIBLIOTEK i zależności NATYWNYCH. "
                 "Trzecia: środowisko uruchomienia — inny UŻYTKOWNIK i UID, brakujące UPRAWNIENIA do "
                 "wolumenów, inna KONFIGURACJA i brakujące sekrety lub zmienne. Plan: porównać "
                 "identyfikator obrazu po obu stronach, sprawdzić architekturę i LOGI startu — "
                 "natychmiastowy błąd zwykle pada jeszcze przed aplikacją."
             ),
             expect="Architektura, tag niedeterministyczny, użytkownik/konfiguracja; porównać ID.")
]


def fill() -> None:
    register(_T)
