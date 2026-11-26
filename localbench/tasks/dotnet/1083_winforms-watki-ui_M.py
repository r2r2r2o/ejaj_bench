"""winforms-watki-ui — WinForms: aktualizacja UI z innego wątku

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="winforms-watki-ui", domain="winforms", difficulty=3, tags=STATIC,
             title="WinForms: aktualizacja UI z innego wątku",
             prompt=("Dlaczego aktualizacja kontrolki WinForms z innego wątku rzuca wyjątek? "
                     "Jak to poprawnie zrobić (`Invoke`/`BeginInvoke`)?"),
             max_tokens=900,
             evaluator=must_have([["invoke"], ["watek", "thread"], ["isrequireinvoke", "cross-thread", "krzyzow",
                                                                   "inny watek", "innego watku"]]),
             expect="Kontrolki mają powinowactwo wątku (UI thread). Z innego wątku trzeba "
                    "`kontrolka.Invoke(() => ...)` lub `BeginInvoke`, najlepiej po sprawdzeniu "
                    "`InvokeRequired`.")
]


def fill() -> None:
    register(_T)
