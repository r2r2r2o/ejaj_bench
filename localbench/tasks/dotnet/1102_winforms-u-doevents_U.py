"""winforms-u-doevents — WinForms: blokująca operacja w wątku interfejsu

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="winforms-u-doevents", domain="winforms", tags=["statyczna"], difficulty=5,
             title="WinForms: blokująca operacja w wątku interfejsu",
             prompt=(
                 "Długa operacja blokuje interfejs. Ktoś proponuje wywoływanie w pętli metody, która "
                 "przetwarza oczekujące komunikaty. Wyjaśnij, dlaczego to zły pomysł, i podaj "
                 "właściwe podejście."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["doevents"],
                 ["reentrancy", "ponown", "zagnieżdżon"],
                 ["async", "await", "task.run"],
                 ["progress", "postęp"],
                 ["cancel", "anulow", "cancellationtoken"],
                 ["zawies", "zamraz", "zamroż", "blokow"],
             ]),
             solution='Wywoływanie `DoEvents` w pętli przetwarza komunikaty wewnątrz bieżącej operacji, co otwiera drzwi do REENTRANCY: użytkownik może kliknąć ten sam przycisk drugi raz, zamknąć formularz albo wywołać inną akcję, zanim pierwsza się skończy — i kod działa wtedy na wpół zmienionym stanie. Do tego pętla nie chroni przed ponownym wejściem, a błędy zagnieżdżonych handlerów wyglądają jak błędy głównej operacji. Właściwe podejście: `Async`/`Await` z `Task.Run` dla pracy w tle, raportowanie POSTĘPU przez `IProgress` (co wraca na wątek UI bez blokowania), możliwość ANULOWANIA przez `CancellationToken`, a na czas pracy wyłączenie przycisków — wątek interfejsu nie może się ZAMRAŻAĆ ani BLOKOWAĆ, ma czekać asynchronicznie.',
             expect="DoEvents daje reentrancy; async/await, IProgress, CancellationToken.")
]


def fill() -> None:
    register(_T)
