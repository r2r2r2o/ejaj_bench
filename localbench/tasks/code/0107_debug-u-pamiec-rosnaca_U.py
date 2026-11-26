"""debug-u-pamiec-rosnaca — Debug: pamięć rośnie i nie wraca (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="debug-u-pamiec-rosnaca", domain="debug", difficulty=5, tags=["statyczna"],
             title="Debug: pamięć rośnie i nie wraca (ultra hard)",
             prompt=(
                 "Usługa po kilku godzinach zjada całą pamięć i trzeba ją restartować. "
                 "Zaprojektuj diagnozę i wskaż typowe przyczyny."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["wyciek", "leak", "nie zwalnia", "nie jest zwalnian", "trzyma referencj"],
                 ["cache", "kesz", "słownik rośnie", "slownik rosnie", "bez limitu", "ttl", "lru"],
                 ["handler", "subskrypcj", "event", "listener", "nie odpięt", "nie odpiet", "rejestracj"],
                 ["zrzut", "heap", "dump", "tracemalloc", "profil", "snapshot", "analiz"],
                 ["globaln", "static", "singleton", "statyczn", "czas życia", "czas zycia"],
                 ["restart", "maskuje", "objaw", "nie rozwiąz", "nie rozwiaz"],
             ]),
             solution=(
                 "Restart maskuje OBJAW, nie rozwiązuje problemu. Diagnoza: porównać ZRZUTY sterty "
                 "(heap dump/snapshot) w odstępach — co przyrosło, to WYCIEK. Typowe przyczyny: "
                 "CACHE/słownik rosnący BEZ LIMITU i TTL, SUBSCKRYPCJE i handlery, których nikt nie "
                 "odpina, oraz obiekty trzymane w polach STATYCZNYCH/singletonach przez cały CZAS "
                 "ŻYCIA procesu. Rozwiązanie zależy od przyczyny: LRU/TTL dla cache, odpinanie "
                 "listenerów, słabe referencje — ale najpierw trzeba zmierzyć, a nie zgadywać."
             ),
             expect="Heap dumpy porównawcze; cache bez TTL, nieodpięte handlery, pola statyczne.")
]


def fill() -> None:
    register(_T)
