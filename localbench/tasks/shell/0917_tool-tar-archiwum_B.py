"""tool-tar-archiwum — Narzędzia: tar — archiwum i rozpakowanie (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="tool-tar-archiwum", domain="narzedzia", difficulty=1, lang="pl",
         title="Narzędzia: tar — archiwum i rozpakowanie (banalne)",
         prompt=("Podaj dwa polecenia: (1) spakowanie katalogu `logs` do `logs.tar.gz`, "
                 "(2) rozpakowanie `logs.tar.gz` w bieżącym katalogu. Format: blok ```bash."),
         max_tokens=300,
         evaluator=kw([("create", ["-czf", "-czvf", "czf"]), ("extract", ["-xzf", "-xzvf", "xzf"])]),
         expect="```bash\ntar -czf logs.tar.gz logs\ntar -xzf logs.tar.gz\n```")
]


def fill() -> None:
    register(_T)
