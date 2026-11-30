# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=winforms-u-doevents
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""winforms-u-doevents — WinForms: blokująca operacja w wątku interfejsu

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="winforms-u-doevents", domain="winforms", tags=["statyczna"], level=6,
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
             expect="""DoEvents daje reentrancy; async/await, IProgress, CancellationToken.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zawies, zamraz, zamroż, blokow.""")
]


def fill() -> None:
    register(_T)
