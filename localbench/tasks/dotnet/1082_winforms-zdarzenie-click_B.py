"""winforms-zdarzenie-click — WinForms: obsługa kliknięcia (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="winforms-zdarzenie-click", domain="winforms", difficulty=1, tags=STATIC,
             title="WinForms: obsługa kliknięcia (banalne)",
             prompt=("Jak w WinForms podpiąć zdarzenie `Click` przycisku do metody obsługi? "
                     "Pokaż kod C# (bez designera)."),
             max_tokens=900,
             evaluator=must_have([["click"], ["+="], ["eventhandler", "sender", "eventargs"]]),
             expect="`przycisk.Click += new EventHandler(Przycisk_Click);` a metoda: "
                    "`private void Przycisk_Click(object sender, EventArgs e) { ... }`. "
                    "Można też `+= (s, e) => {...}`.")
]


def fill() -> None:
    register(_T)
