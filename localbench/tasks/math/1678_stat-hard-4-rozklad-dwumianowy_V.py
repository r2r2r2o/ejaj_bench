# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-hard-4-rozklad-dwumianowy
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""stat-hard-4-rozklad-dwumianowy — Statystyka: prawdopodobieństwo co najmniej jednego sukcesu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import number_is, Task, register
from localbench.util import fold_diacritics

_EXACT = 100 * (1 - (5 / 6) ** 10)  # 83,849…%
_BASE = number_is(round(_EXACT, 3), tol=0.05)
_PERCENT = re.compile(r'(?<![\d.,])(\d+(?:[.,]\d+)?)\s*(?:%|proc)')
_CLAUSE_END = re.compile(r'[;!?\n]|\.(?!\d)')
# Wartości pomocnicze wolno podać obok wyniku, jeśli zdanie mówi, czym są.
_AUXILIARY = (
    ((16.0, 16.3), re.compile(r'nie wypad|zadn|ani (?:jedn|raz)|brak|zero szost|bez szost|'
                              r'dopelnien|(?:^|[^\d.,])1\s*[-–]\s*#')),
    ((16.6, 16.7), re.compile(r'1/6|jednym rzuc|pojedyncz|kazdym rzuc|w rzucie|jednej szost')),
)
_REJECTED_BEFORE = re.compile(r'(?:\bnie|zamiast)\s+(?:jest\s+|to\s+|wynosi\s+)?[~≈]?\s*$')
_REJECTED_AFTER = re.compile(r'^\s*\)?\s*,?\s*(?:to\s+|jest\s+)?(?:blad|bledn|niepoprawn|zle\b)')
_ALTERNATIVE = re.compile(r'^\s*\)?\s*,?\s*(?:lub|albo|czy|ewentualnie|or)\s+[~≈]?\s*\d')


def _at_least_one_six(text: str, ref: str = '') -> tuple[float, str]:
    """Ostatni zadeklarowany procent to 83,8% (±0,05 p.p. od 83,85%), bez alternatywy."""
    body = fold_diacritics(presentation_text(text)).casefold()
    answers: list[float] = []
    for m in _PERCENT.finditer(body):
        value = float(m.group(1).replace(',', '.'))
        before, after = body[:m.start()], body[m.end():]
        clause = _CLAUSE_END.split(before)[-1] + ' # ' + _CLAUSE_END.split(after)[0]
        if value >= 100:
            continue  # 166,7% z pułapki albo granica „nie więcej niż 100%”
        if any(lo <= value <= hi and marker.search(clause) for (lo, hi), marker in _AUXILIARY):
            continue
        if _REJECTED_BEFORE.search(before[-24:]) or _REJECTED_AFTER.search(after[:30]):
            continue
        if _ALTERNATIVE.search(after[:20]):
            return 0.0, f'alternatywny wynik po {m.group(0)}'
        answers.append(value)
    if not answers:
        return 0.0, 'brak wyniku w procentach'
    if abs(answers[-1] - _EXACT) <= 0.05:
        return 1.0, f'ok: {answers[-1]}%'
    return 0.0, f'ostatni wynik {answers[-1]}%, oczekiwano 83,8% (dokładność 0,1 p.p.)'


_at_least_one_six.params = _BASE.params  # type: ignore[attr-defined]

_T: list[Task] = [
    Task(key="stat-hard-4-rozklad-dwumianowy", domain="statystyka", level=5,
             title="Statystyka: prawdopodobieństwo co najmniej jednego sukcesu",
             prompt=("Rzucasz kostką 10 razy. Jakie jest prawdopodobieństwo, że co najmniej raz "
                     "wypadnie szóstka? Podaj wynik w procentach z dokładnością do 0,1 p.p."),
             max_tokens=450,
             evaluator=_at_least_one_six,
             expect="≈83,8%. Łatwiej liczyć dopełnienie: (5/6)^10 ≈ 0,1615, więc 1 − 0,1615 "
                    "= 0,8385 → 83,8%. Pułapka: 10 × (1/6) = 166% — prawdopodobieństwo nie może "
                    "przekroczyć 100%, a suma zdarzeń się podwójnie liczy.",
             solution="P(co najmniej jedna szóstka) = 1 − P(zero szóstek) = 1 − (5/6)^10 "
                      "= 1 − 0,16151 = 0,8385 → 83,8%. Nie wolno sumować 10·(1/6), bo zdarzenia "
                      "się nakładają.")
]


def fill() -> None:
    register(_T)
