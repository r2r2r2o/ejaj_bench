"""tool-v-curl-diagnostyka — Narzędzia: żądanie HTTP kończy się tajemniczo

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="tool-v-curl-diagnostyka", domain="narzedzia", difficulty=4,
             title="Narzędzia: żądanie HTTP kończy się tajemniczo",
             prompt=(
                 "Żądanie zwraca pustą odpowiedź albo dziwny kod, a narzędzie nie mówi nic więcej. "
                 "Opisz, jak zebrać pełną diagnostykę jednym poleceniem."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["-v", "verbose", "szczegół"],
                 ["nagłówk", "header"],
                 ["tls", "ssl", "certyfikat", "handshake"],
                 ["przekierowan", "redirect", "-l"],
                 ["kod", "status", "http_code"],
                 ["czas", "time", "łączeni", "connect"],
             ]),
             solution=(
                 "Tryb `-v` (albo `--trace`) pokazuje pełną wymianę: NA-GŁÓWKI żądania i "
                 "odpowiedzi, etap połączenia i ewentualny błąd TLS. Do tego `--include` dokłada "
                 "nagłówki do treści, a `-L` ujawnia PRZEKIEROWANIA — bez niego widzisz tylko 3xx i "
                 "puste ciało. Diagnostykę zamyka `--write-out` z KODEM statusu oraz CZASAMI "
                 "(łączenie, pierwszy bajt, całość), co od razu mówi, czy problem jest w sieci, w "
                 "TLS, czy w aplikacji. Dopiero te trzy warstwy razem dają pełny obraz."
             ),
             expect="-v pokazuje nagłówki i TLS; -L przekierowania; --write-out z kodami i czasami.")
]


def fill() -> None:
    register(_T)
