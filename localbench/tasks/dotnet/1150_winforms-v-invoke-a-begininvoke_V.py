# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=winforms-v-invoke-a-begininvoke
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""winforms-v-invoke-a-begininvoke — WinForms: `Invoke` a `BeginInvoke` (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='winforms-v-invoke-a-begininvoke', domain='winforms',
             level=5,
             tags=['statyczna'],
             title='WinForms: `Invoke` a `BeginInvoke` (V)',
             prompt='Aktualizacja kontrolki z wątku roboczego raz działa synchronicznie i blokuje wątek, raz wykonuje się po zakończeniu metody. Od czego zależy wybór i kiedy prowadzi to do zakleszczenia?',
             max_tokens=950,
             evaluator=must_have([
                 ['invoke'],
                 ['begininvoke'],
                 ['zakleszcz', 'deadlock', 'czeka', 'blokuj'],
                 ['wątek interfejsu', 'watku interfejsu', 'ui', 'komunikatu'],
             ]),
             solution='INVOKE wykonuje delegat SYNCHRONICZNIE: wątek roboczy czeka, aż wątek INTERFEJSU wykona metodę, więc blokuje się na czas obsługi. BEGININVOKE tylko odkłada delegat do KOLEJKI i wraca natychmiast, więc metoda kończy się, zanim kontrolka zostanie zaktualizowana. Zakleszczenie powstaje, gdy wątek roboczy ma Invoke, a wątek interfejsu czeka na niego (np. na wynik albo na zakończenie wątku) — oba czekają na siebie. Zasada: z wątku roboczego używać BeginInvoke, gdy nie jest potrzebny wynik; Invoke tylko wtedy, gdy trzeba znać wynik, i nigdy nie wywoływać go pod blokadą trzymaną przez wątek interfejsu. Nowoczesna alternatywa to await i asynchroniczne metody zamiast ręcznego marshalingu.',
             expect="""INVOKE wykonuje delegat SYNCHRONICZNIE: wątek roboczy czeka, aż wątek INTERFEJSU wykona metodę, więc blokuje się na czas obsługi.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: begininvoke.""")
]


def fill() -> None:
    register(_T)
