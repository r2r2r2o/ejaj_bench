# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-h-kolejnosc-dzialan-potegi
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""mat-h-kolejnosc-dzialan-potegi — Matematyka: potęga a minus (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re
from localbench.util import fold_diacritics

def _minus_potegi(text: str, reference: str = '') -> tuple[float, str]:
    import re
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or '').lower()).replace('−', '-').replace('**', '^')
    power = r'(?:²|\^\s*2)'
    signed = r'([+-]?\s*9)(?!\d)'
    unparenthesized = re.findall(r'(?<![\d(])-\s*3\s*' + power + r'\s*=\s*' + signed, body)
    parenthesized = re.findall(r'\(\s*-\s*3\s*\)\s*' + power + r'\s*=\s*' + signed, body)
    def normalize(xs):
        return [int(x.replace(' ', '')) for x in xs]
    if unparenthesized and parenthesized:
        correct = all(n == -9 for n in normalize(unparenthesized)) and all(n == 9 for n in normalize(parenthesized))
    else:
        correct = bool(re.match(r'^\s*-9\s*(?:,|;|i)\s*\+?9(?!\d)', body))
    if not correct:
        return 0.0, 'należy przypisać -9 i 9 do właściwych wyrażeń'
    explanation = ('nawias' in body and any(x in body for x in ('potegow', 'pierwszenstwo', 'silniejsz', 'kolejnosc')))
    return (1.0, 'poprawne wyniki i wyjaśnienie') if explanation else (0.5, 'brak wyjaśnienia nawiasów i pierwszeństwa')

_T: list[Task] = [
    Task(key='mat-h-kolejnosc-dzialan-potegi', domain='matematyka', level=4, tags=["edge"],
             title='Matematyka: potęga a minus (H)',
             prompt='Ile wynosi −3² oraz (−3)²? Podaj obie wartości i wyjaśnij różnicę w zapisie.',
             max_tokens=900,
             evaluator=_minus_potegi,
             solution='−3² = −9, bo POTĘGOWANIE jest SILNIEJSZE od minusa: wyrażenie czyta się jako −(3²) = −(9). Natomiast (−3)² = 9, bo NAWIAS obejmuje całą liczbę ze znakiem, więc podnosimy do kwadratu −3. Różnica jest wyłącznie w ZAPISIE, a nie w matematyce — ale prowadzi do poważnych błędów w kodzie i arkuszach: w wielu językach `-3**2` też daje −9 (Python: −9), a `pow(-3, 2)` daje 9. Reguła: minus przed potęgą dotyczy WYNIKU potęgowania, chyba że nawias zmienia kolejność. To pierwszeństwo operatorów: potęgowanie wiąże silniej niż jednoargumentowy minus.',
             expect='−3² = −9 (potęgowanie silniejsze od minusa), (−3)² = 9 (nawias obejmuje znak).')
]


def fill() -> None:
    register(_T)
