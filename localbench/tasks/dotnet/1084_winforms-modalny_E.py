"""winforms-modalny — WinForms: ShowDialog vs Show

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="winforms-modalny", domain="winforms", difficulty=2, tags=STATIC,
             title="WinForms: ShowDialog vs Show",
             prompt="Czym różni się `ShowDialog()` od `Show()` w WinForms?",
             max_tokens=450,
             evaluator=must_have([["showdialog", "modaln", "modal"], ["show", "niemodaln", "niemodal"]]),
             expect="`ShowDialog()` otwiera okno modalnie (blokuje okno nadrzędne, zwraca "
                    "`DialogResult`), `Show()` niemodalnie (nie blokuje).")
]


def fill() -> None:
    register(_T)
