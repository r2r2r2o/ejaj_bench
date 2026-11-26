"""tool-docker-podstawy — Narzędzia: Docker — obraz a kontener

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="tool-docker-podstawy", domain="narzedzia", difficulty=1, lang="pl",
         title="Narzędzia: Docker — obraz a kontener",
         prompt=("Czym różni się obraz (image) od kontenera? W poleceniu `docker run -d -p 8080:80 nginx` "
                 "wskaż, który port jest na hoście, a który w kontenerze. Format: dwa zdania."),
         max_tokens=350,
         evaluator=kw([("obraz", ["obraz", "image", "szablon", "niemutowaln", "read-only", "warstw"]),
                       ("kontener", ["kontener", "uruchomion", "instancj", "proces"]),
                       ("port", ["8080", "hosta", "host"])]),
         expect="Obraz to niemutowalny szablon (zbiór warstw), kontener to jego uruchomiona instancja. "
                "W `-p 8080:80` port 8080 jest na hoście, a 80 w kontenerze.")
]


def fill() -> None:
    register(_T)
