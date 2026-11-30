# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logika-u-zdanie-o-sobie
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""logika-u-zdanie-o-sobie — Logika: zdanie, które mówi o własnej prawdziwości (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.answer_fields import answer_fields
from localbench.util import fold_diacritics

def _liar_assignments(text: str, reference: str = '') -> tuple[float, str]:
    count = 'liczba zgodnych przypisan'
    allowed = {'dla p': ('f', '0', 'falsz'), 'dla f': ('p', '1', 'prawda'), count: ('0', 'zero')}
    fields = answer_fields(text, tuple(allowed))
    if fields is None:
        return 0.0, 'niepoprawny układ pól'
    valid = {key: fold_diacritics(value.casefold()) in allowed[key] for key, value in fields.items()}
    cases = sum(valid.get(key, False) for key in ('dla p', 'dla f'))
    has_count = valid.get(count, False)
    score = 0.25 * cases + 0.5 * has_count
    if not all(valid.values()):
        score = min(score, 0.5)
    return score, f'poprawne przypadki={cases}/2 | liczba zgodnych przypisań={has_count}'

_T: list[Task] = [
    Task(key="logika-u-zdanie-o-sobie", domain="logika",
             level=6,
             title="Logika: zdanie, które mówi o własnej prawdziwości (U)",
             prompt=(
                 "Zdanie Z brzmi: „To zdanie jest fałszywe albo 2 + 2 = 5”. W logice klasycznej "
                 "oblicz wartość treści tego zdania osobno przy założeniu, że Z przypisano P (prawdę) "
                 "i że przypisano mu F (fałsz). Policz, w ilu przypadkach obliczona wartość jest zgodna "
                 "z przypisaną. Podaj trzy linie: `Dla P: <wartość treści>`, `Dla F: <wartość treści>`, "
                 "`Liczba zgodnych przypisań: <liczba>`. Wartości oznacz P/F, 1/0 lub zapisz słownie."
             ),
             max_tokens=1100,
             evaluator=_liar_assignments,
             solution="Dla P: F\nDla F: P\nLiczba zgodnych przypisań: 0", expect="""Dla P: F
Dla F: P
Liczba zgodnych przypisań: 0""")
]


def fill() -> None:
    register(_T)
