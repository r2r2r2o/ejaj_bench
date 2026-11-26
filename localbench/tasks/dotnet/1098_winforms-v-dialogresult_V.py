"""winforms-v-dialogresult — WinForms: okno zamyka się mimo błędnej walidacji

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="winforms-v-dialogresult", domain="winforms", tags=["statyczna"], difficulty=4,
             title="WinForms: okno zamyka się mimo błędnej walidacji",
             prompt=(
                 "Okno dialogowe kończy pracę komunikatem sukcesu także po nieudanej walidacji. "
                 "Wyjaśnij przyczynę i popraw."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["dialogresult"],
                 ["przycisk", "button", "acceptbutton"],
                 ["none", "dialogresult.none"],
                 ["closing", "formclosing", "zamykan"],
                 ["walidacj", "cancel", "anuluj"],
             ]),
             solution=(
                 "Przycisk ma ustawioną właściwość `DialogResult`, więc kliknięcie ustawia wynik "
                 "okna i automatycznie je zamyka — niezależnie od tego, co mówi WALIDACJA. Poprawka: "
                 "w obsłudze kliknięcia sprawdzić dane i przy błędzie ustawić `DialogResult = "
                 "DialogResult.NONE`, co anuluje zamknięcie; wynik ustawić dopiero po sukcesie. "
                 "Drugie miejsce kontroli to zdarzenie `FormClosing`, gdzie można przerwać zamykanie "
                 "przez `e.Cancel = True`. Warto też ustawić `AcceptButton` formularza, żeby Enter "
                 "szedł tą samą, sprawdzoną ścieżką."
             ),
             expect="DialogResult na przycisku zamyka okno; ustaw None i anuluj w FormClosing.")
]


def fill() -> None:
    register(_T)
