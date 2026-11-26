"""linux-v-liczba-otwartych-plikow — Linux: już otwarte pliki znikają z widoku

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="linux-v-liczba-otwartych-plikow", domain="linux", difficulty=4,
             title="Linux: już otwarte pliki znikają z widoku",
             prompt=(
                 "Aplikacja działa, ale zapisane pliki nie pojawiają się na dysku, a narzędzia "
                 "pokazują niezgodne rozmiary. Opisz podejrzane mechanizmy i kolejność sprawdzeń."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["zamontowan", "mount", "nakładk", "overlay"],
                 ["bufor", "page cache", "write-back", "nie zsynchroniz"],
                 ["usunięt", "open file", "trzymany", "deskryptor"],
                 ["sync", "fsync", "fsfreeze"],
                 ["`df`", "`du`", "df -h", "df -i", "du -sh", "du -sb", "rozmiar", "statystyk"],
             ]),
             solution=(
                 "Pierwsze podejrzenie: plik trafia do innego ZAMONTOWANIA — np. do warstwy "
                 "OVERLAY albo do katalogu, który został przesłonięty późniejszym montowaniem, "
                 "więc zapis idzie w miejsce, którego nie widać. Drugie: dane siedzą w BUFORZE "
                 "stron i czekają na synchronizację, więc `sync`/`fsync` zmienia obraz. Trzecie: "
                 "plik został USUNIĘTY, ale proces nadal trzyma DESKRYPTOR, więc zapis kontynuuje do "
                 "nieistniejącego wpisu. Czwarte: różne narzędzia liczą inaczej — `du` pokazuje "
                 "zużycie bloków, a `df` zajętość systemu plików, stąd rozbieżność."
             ),
             expect="Inne zamontowanie/overlay, bufor zapisu, usunięty trzymany plik, df vs du.")
]


def fill() -> None:
    register(_T)
