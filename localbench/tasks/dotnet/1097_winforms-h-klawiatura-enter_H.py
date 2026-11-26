"""winforms-h-klawiatura-enter — WinForms: Enter w polu tekstowym

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="winforms-h-klawiatura-enter", domain="winforms", difficulty=3, tags=["edge", "statyczna"],
             title="WinForms: Enter w polu tekstowym",
             prompt=(
                 "Formularz ma reagować na Enter w polu tekstowym, ale nie wysyłać formularza, gdy "
                 "użytkownik tylko przechodzi między polami. Opisz obsługę."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["keydown", "keypress", "keyup"],
                 ["handled", "suppres"],
                 ["multiline", "acceptsreturn", "jednolinijkow"],
                 ["processcmdkey", "isinputkey", "dialogresult"],
             ]),
             solution=("Jednolinijkowy TextBox może dostać Enter w KeyDown, np. gdy formularz "
                       "nie ma AcceptButton. W handlerze sprawdź Keys.Enter, ustaw SuppressKeyPress "
                       "i przejdź do kolejnego pola. Gdy AcceptButton obsługuje Enter wcześniej, "
                       "zmień tę konfigurację albo rozważ ProcessCmdKey/IsInputKey. DialogResult "
                       "określa wynik dialogu, a nie wybiera domyślnego przycisku. Multiline i "
                       "AcceptsReturn mają znaczenie dla wpisywania nowej linii."),
             expect="Enter może trafić do KeyDown; uwzględnij AcceptButton i SuppressKeyPress, w razie potrzeby ProcessCmdKey.")
]


def fill() -> None:
    register(_T)
