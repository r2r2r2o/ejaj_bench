# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fil-v-kwant-istnienie
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""fil-v-kwant-istnienie — Logika: kwantyfikatory a istnienie

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re
from localbench.tasks._internal.answer_fields import answer_fields

def _existence_formula(text: str) -> bool | None:
    """Normalize the requested one-quantifier fragment to ∃P or ¬∃P.

    Return the negation of ∃P, or None for syntax errors and other meanings.
    """
    body = re.sub(r'\\(?:left|right)\b|\\[()\[\],;! ]|\$', '', text.casefold())
    for alias, symbol in ((r'\\?(?:lnot|neg)\b|\bnot\b|[~!]', '¬'),
                          (r'\\exists\b|\bexists\b', '∃'), (r'\\forall\b|\bforall\b', '∀')):
        body = re.sub(alias, symbol, body)
    # The only atom is P(variable); all other valid tokens are unary prefixes.
    atom = re.search(r'p\s*\(\s*([a-z][0-9]*)\s*\)\s*([)\s]*)$', body)
    if not atom:
        return None
    prefix = re.fullmatch(
        r'([¬\s(]*)([∃∀])\s*([a-z][0-9]*)\s*[:.]?([¬\s(]*)', body[:atom.start()],
    )
    if not prefix or prefix[3] != atom[1]:
        return None
    outer, quantifier, _, inner = prefix.groups()
    if outer.count('(') + inner.count('(') != atom[2].count(')'):
        return None
    # ∀Q is ¬∃¬Q; two negations on either side cancel.
    universal = quantifier == '∀'
    if bool(inner.count('¬') % 2) != universal:
        return None
    return bool(outer.count('¬') % 2) != universal

def _pegasus_statements(text: str, reference: str = '') -> tuple[float, str]:
    fields = answer_fields(text, ('a', 'b'))
    if fields is None:
        return 0.0, 'niepoprawny układ pól'
    checks = []
    for label, negated, truth in (('a', False, ('f', '0', 'fałsz')), ('b', True, ('p', '1', 'prawda'))):
        formula, separator, result = fields.get(label, '').rpartition(';')
        checks.append(bool(separator and _existence_formula(formula) is negated and result.strip().casefold() in truth))
    return 0.5 * sum(checks), f'istnienie={checks[0]} | nieistnienie={checks[1]}'

_T: list[Task] = [
    Task(key="fil-v-kwant-istnienie", domain="filozofia", level=5,
             title="Logika: kwantyfikatory a istnienie",
             prompt=("Niech P(x) oznacza, że x jest Pegazem. Zapisz zdania A („Pegaz istnieje”) "
                     "i B („Pegaz nie istnieje”) jako poprawne składniowo, zamknięte formuły. "
                     "Każda ma zawierać predykat P, dokładnie jeden kwantyfikator oraz w razie "
                     "potrzeby negację i nawiasy. Osobno oceń prawdziwość każdej formuły w "
                     "niepustej dziedzinie, w której żaden obiekt nie spełnia P. Zapisz dwie linie: "
                     "`A: <formuła>; <wartość>` i `B: <formuła>; <wartość>`. Wartości podaj jako P/F, 1/0 lub słownie."),
             max_tokens=600,
             evaluator=_pegasus_statements,
             solution="A: ∃x P(x); F\nB: ¬∃x P(x); P", expect="""A: ∃x P(x); F
B: ¬∃x P(x); P""")
]


def fill() -> None:
    register(_T)
