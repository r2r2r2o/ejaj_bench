"""linux-systemd — Linux: systemd unit

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-systemd", domain="linux", difficulty=3, lang="pl", title="Linux: systemd unit",
         prompt=("Napisz unit `mojaaplikacja.service` uruchamiający `/opt/app/serwer --port 8080` jako użytkownika "
                 "`app`, z restartem przy błędzie i limitem pamięci 512M.\nZwróć plik w ```ini."),
         max_tokens=900,
         evaluator=kw([("[Unit]", ["[unit]"]), ("[Service]", ["[service]"]), ("ExecStart", ["execstart"]),
                       ("User=", ["user="]), ("Restart=", ["restart="]), ("MemoryMax", ["memorymax", "memorylimit"])]),
         expect="[Unit] Description=... / [Service] ExecStart=/opt/app/serwer --port 8080, User=app, Restart=on-failure, "
                "MemoryMax=512M / [Install] WantedBy=multi-user.target")
]


def fill() -> None:
    register(_T)
