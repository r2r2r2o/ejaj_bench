"""tool-dockerfile — Narzędzia: Dockerfile dla aplikacji Python

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="tool-dockerfile", domain="narzedzia", difficulty=2, lang="pl",
         title="Narzędzia: Dockerfile dla aplikacji Python",
         prompt=("Napisz Dockerfile dla aplikacji Python z `requirements.txt`, uruchamianej jako "
                 "nieuprzywilejowany użytkownik. Wymagane: bazowy obraz slim (nie `latest`), instalacja "
                 "zależności, `USER`, `CMD`. Zwróć kod w ```dockerfile."),
         max_tokens=600,
         evaluator=kw([("FROM", ["from python", "from alpine", "from debian", "from ubuntu"]),
                       ("zależności", ["requirements.txt", "pip install"]),
                       ("USER", ["user "]),
                       ("CMD", ["cmd "])],
                      forbidden=["from python:latest"]),
         expect="```dockerfile\nFROM python:3.12-slim\nWORKDIR /app\nCOPY requirements.txt .\n"
                "RUN pip install --no-cache-dir -r requirements.txt\nCOPY . .\n"
                "RUN useradd -m app\nUSER app\nCMD [\"python\", \"app.py\"]\n```")
]


def fill() -> None:
    register(_T)
