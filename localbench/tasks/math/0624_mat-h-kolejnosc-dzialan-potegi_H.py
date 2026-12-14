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

import re

from localbench.answer_fields import presentation_text, scalar
from localbench.tasks import Task, register
from localbench.tasks._internal.single_answer import ALTERNATIVE
from localbench.util import fold_diacritics

_EXPRESSIONS = re.compile(r'(?:(?P<with_parens>\(\s*-\s*3\s*\))|(?P<without_parens>(?<![\w(])-\s*3))\s*²\s*=')
_PAIR = re.compile(r'([+-]?\d+(?:[.,]\d+)?)\s*(?:,|;|\bi\b)\s*([+-]?\d+(?:[.,]\d+)?)'
                   r'[ \t]*(?=[:.!](?!\d)|\n|$)')
_END = re.compile(r'\n|[;:]|\.(?!\d)|,(?!\d)|\b(?:oraz|natomiast|bo|gdyz|poniewaz)\b')
_FIRST_POWER = re.compile(
    r'\bpotegowan\w*\s+(?:jest\s+)?(?:silniejsz\w*|ma\s+pierwszenstwo|wiaze\s+silniej)|'
    r'\b(?:najpierw|pierw)\b[^.!;\n]{0,60}\b(?:poteg\w*|kwadrat\w*)\b[^.!;\n]{0,50}\b(?:znak|minus\w*)\b|'
    r'\bminus\w*\s+(?:stosuj\w*\s+)?(?:po|dotyczy wyniku)\s+(?:kwadra[tc]\w*|potegowan\w*)'
)
_SIGNED_BASE = re.compile(
    r'\bnawias\w*\s+(?:obejm\w*|zawier\w*|wlacz\w*)\b[^.!;\n]{0,35}(?:\b(?:minus\w*|znak\w*)\b|-\s*3)|'
    r'\b(?:podnos\w*|poteguj\w*)\b[^.!;\n]{0,60}(?:\b(?:ze? znakiem|liczbe ujemna)\b|-\s*3)'
)
_WRONG_PRIORITY = re.compile(
    r'\bminus\w*\s+(?:jest silniejsz\w*|(?:maja?|ma)\s+pierwszenstwo|wiaze silniej)[^.!;\n]*\bpotegowan\w*'
)
_UNSIGNED_WORK = re.compile(r'-\(\s*(?:3\s*²|9)\s*\)')
_SIGNED_WORK = re.compile(r'\(\s*-\s*3\s*\)\s*[·×*]\s*\(\s*-\s*3\s*\)')


def _minus_potegi(text: str, _ref: str = '') -> tuple[float, str]:
    body = re.sub(r'(?:\^|\*\*)\s*(?:\{\s*2\s*\}|2(?!\d))', '²', text)
    body = fold_diacritics(presentation_text(body)).casefold().replace(r'\left', '').replace(r'\right', '')
    body = body.replace(r'\cdot', '·').replace(r'\times', '×')
    fields = list(_EXPRESSIONS.finditer(body))
    results = {'without_parens': [], 'with_parens': []}
    work_shown = set()
    for i, match in enumerate(fields):
        end = fields[i + 1].start() if i + 1 < len(fields) else len(body)
        field = _END.split(body[match.end():end], maxsplit=1)[0].strip().removesuffix(' i').strip()
        *work, final = field.split('=')
        expected = 9 if match.lastgroup == 'with_parens' else -9
        rewrite = _SIGNED_WORK if expected == 9 else _UNSIGNED_WORK
        if any(rewrite.fullmatch(step.strip()) for step in work):
            work_shown.add(match.lastgroup)
        if scalar(final) is None and rewrite.fullmatch(final.strip()):
            work_shown.add(match.lastgroup)
            final = str(expected)
        results[match.lastgroup].append(
            '%' not in field and scalar(final) == expected and not ALTERNATIVE.search(field)
            and all(scalar(step) == expected or rewrite.fullmatch(step.strip()) for step in work)
        )

    if not fields and (pair := _PAIR.match(body)):
        results['without_parens'].append(scalar(pair[1]) == -9)
        results['with_parens'].append(scalar(pair[2]) == 9)

    explained_first = 'without_parens' in work_shown or bool(_FIRST_POWER.search(body))
    explained_second = 'with_parens' in work_shown or bool(_SIGNED_BASE.search(body))
    explained = explained_first and explained_second and not _WRONG_PRIORITY.search(body)
    right_values = sum(bool(values) and all(values) for values in results.values())
    return (right_values + int(explained)) / 3, f'poprawne wartości: {right_values}/2; wyjaśnienie: {explained}'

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
