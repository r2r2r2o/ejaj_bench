"""fil-v-wolna-wola — Metafizyka: wolna wola a determinizm

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="fil-v-wolna-wola", domain="filozofia", difficulty=4,
             title="Metafizyka: wolna wola a determinizm",
             prompt=(
                 "Sformułuj „dylemat wolnej woli” jako układ trzech twierdzeń, z których "
                 "każde wydaje się prawdziwe, a razem są sprzeczne. Nazwij trzy znane "
                 "stanowiska i powiedz, które twierdzenie odrzuca każde z nich."
             ),
             max_tokens=600,
             evaluator=must_have([["determinizm"], ["wolna wola", "wolnej woli"],
                                  ["niezgodn", "niekompatybiln", "nie da się pogodzić", "nie da sie pogodzic"],
                                  ["kompatybilizm"], ["libertarianizm"], ["twardy determinizm"]]),
             solution="TRYLEMAT: determinizm jest prawdziwy; wolna wola istnieje; oraz determinizm i wolna wola są NIEZGODNE. Kompatybilizm odrzuca niezgodność, libertarianizm odrzuca determinizm, a twardy determinizm odrzuca wolną wolę.",
             expect="Determinizm, wolna wola, ich niezgodność: kompatybilizm odrzuca trzecią tezę, libertarianizm pierwszą, twardy determinizm drugą.")
]


def fill() -> None:
    register(_T)
