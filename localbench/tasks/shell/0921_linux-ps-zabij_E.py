"""linux-ps-zabij — Linux: znajdź i zatrzymaj proces

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-ps-zabij", domain="linux", difficulty=2, lang="pl",
         title="Linux: znajdź i zatrzymaj proces",
         prompt=("Serwer `api_server` zjada CPU. Podaj polecenia: (1) znalezienie PID po nazwie "
                 "(z pełną linią polecenia), (2) wysłanie grzecznego sygnału zakończenia. "
                 "Format: blok ```bash."),
         max_tokens=500,
         evaluator=kw([("szukanie", ["pgrep", "ps aux | grep", "ps -ef", "ps ax"]),
                       ("sygnał", ["-15", "-term", "sigterm", "kill "])]),
         expect="```bash\npgrep -af api_server\nkill -15 <PID>   # SIGTERM = grzeczna prośba o zakończenie\n```")
]


def fill() -> None:
    register(_T)
