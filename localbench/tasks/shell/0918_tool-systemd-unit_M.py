"""tool-systemd-unit — Narzędzia: systemd — unit usługi

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="tool-systemd-unit", domain="narzedzia", difficulty=3, lang="pl",
         title="Narzędzia: systemd — unit usługi",
         prompt=("Napisz minimalny unit systemd dla usługi `/usr/local/bin/api`, uruchamianej po sieci, "
                 "z automatycznym restartem po błędzie i włączanej przy starcie systemu. "
                 "Zwróć kod w ```ini."),
         max_tokens=600,
         evaluator=kw([("sekcje", ["[unit]", "[service]", "[install]"]),
                       ("sieć", ["after=network", "after=network-online", "wants=network"]),
                       ("restart", ["restart=on-failure"]),
                       ("install", ["wantedby=multi-user.target"])]),
         expect="```ini\n[Unit]\nDescription=API\nAfter=network-online.target\nWants=network-online.target\n\n"
                "[Service]\nExecStart=/usr/local/bin/api\nRestart=on-failure\n\n"
                "[Install]\nWantedBy=multi-user.target\n```")
]


def fill() -> None:
    register(_T)
