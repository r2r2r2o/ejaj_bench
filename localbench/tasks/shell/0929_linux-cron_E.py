"""linux-cron — Linux: cron co 5 minut

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _cron(text: str) -> tuple[float, str]:
    import re

    body = (text or "").replace("\u00a0", " ")
    if re.search(r"\*/\s*5\s+\*\s+\*\s+\*\s+\*\s+\S+", body):
        return 1.0, "poprawnie */5 * * * *"
    if re.search(r"\*/\s*5", body):
        return 0.6, "brak pełnego wpisu (5 pól + polecenie)"
    return 0.0, "oczekiwano wpisu */5 * * * * <polecenie>"

_T: list[Task] = [
    Task(key="linux-cron", domain="linux", difficulty=2, lang="pl",
         title="Linux: cron co 5 minut",
         prompt="Podaj wpis crona uruchamiający `/usr/local/bin/job` co 5 minut. Format: `Wpis: ...`.",
         max_tokens=250,
         evaluator=lambda t, _=(""): _cron(t),
         expect="Wpis: */5 * * * * /usr/local/bin/job")
]


def fill() -> None:
    register(_T)
