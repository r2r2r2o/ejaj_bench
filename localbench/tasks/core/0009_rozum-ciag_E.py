# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rozum-ciag
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1000,"typ":"string","wynik_pole":"wynik"}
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
"""rozum-ciag — Wykrycie reguły ciągu

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import number_is, Task, register
from localbench.tasks._internal.single_answer import single_answer
from localbench.util import fold_diacritics

_NEXT = single_answer(number_is(42))
_TIMES = r'\s*[·*x×]\s*'
# Poprawne zasady: n(n+1) / iloczyny kolejnych liczb albo różnice rosnące o 2.
_RULES = tuple(re.compile(p) for p in (
    r'\bn' + r'\s*[·*x×]?\s*' + r'\(\s*n\s*\+\s*1\s*\)',
    r'\(\s*n\s*\+\s*1\s*\)\s*[·*x×]?\s*n\b',
    r'\bn\s*(?:\^\s*2|²|\*\*\s*2)\s*\+\s*n\b',
    r'(?:kolejn|sasiedn)\w*[^.;\n]{0,40}(?:mnoz|iloczyn)\w*|(?:mnoz|iloczyn)\w*[^.;\n]{0,40}(?:kolejn|sasiedn)\w*',
    r'\b1' + _TIMES + r'2\b[^.;\n]{0,40}\b2' + _TIMES + r'3\b',
    r'\b6' + _TIMES + r'7\b',
    r'(?:roznic|przyrost|dodaj|zwieksz|rosn)\w*[^.;\n]{0,65}(?:\bo\s*2\b|\bo\s*dwa\b|\b4\s*[,; ]\s*6\s*[,; ]\s*8\b)',
    r'\b(?:kolejn\w*\s+)?liczb\w*\s+parzyst\w*',
    r'roznic\w*\s+(?:drugiego\s+rzedu|roznic\w*|miedzy\s+roznicami)[^.;\n]{0,30}\bstal\w*',
))
# Fałszywe zasady, chyba że zanegowane („to nie jest ciąg arytmetyczny”).
_WRONG = tuple(re.compile(p) for p in (
    r'\b2\s*(?:\^|\*\*)\s*n\b|\bpoteg\w*\s+(?:dwojki|liczby\s+2)',
    r'\bn\s*(?:\^\s*2|²|\*\*\s*2)(?!\s*\+\s*n)',
    r'\barytmetyczn\w*|\bgeometryczn\w*',
    r'(?<!rzedu )(?<!roznic )\b(?:stal\w*\s+roznic\w*|roznic\w*\s+(?:sa\s+|jest\s+)?stal\w*)',
))


def _asserted(pattern: re.Pattern, text: str) -> bool:
    return any(not re.search(r'\bnie\b(?:\s+\w+){0,2}\s*$', text[max(0, m.start() - 25):m.start()])
               for m in pattern.finditer(text))


def _sequence(text: str, reference: str = '') -> tuple[float, str]:
    """42 przy `Następna:` i zasada ciągu: poprawna — 1, brak albo nierozpoznana — 0,5/0, fałszywa — 0."""
    score, detail = _NEXT(text, reference)
    if score < 1:
        return 0.0, detail
    body = fold_diacritics(presentation_text(text)).casefold().replace('−', '-')
    reason = re.sub(r'\bnastepna\s*:\s*[-+]?\d+(?:[.,]\d+)?', '', body)
    if any(_asserted(p, reason) for p in _WRONG) and not re.search(r'\bdrugiego\s+rzedu\b', reason):
        return 0.0, 'fałszywa zasada ciągu'
    if any(p.search(reason) for p in _RULES):
        return 1.0, 'Następna: 42; zasada n(n+1) albo różnice rosnące o 2'
    if len(re.findall(r'[^\W\d_]{2,}', reason)) >= 4:
        return 0.5, 'Następna: 42, nierozpoznana zasada'
    return 0.0, 'Następna: 42 bez uzasadnienia'


_sequence.params = _NEXT.params  # type: ignore[attr-defined]  # register() wiąże etykietę z polecenia
_sequence.requires = []  # type: ignore[attr-defined]  # jak dotychczasowa osłona review


_T: list[Task] = [
    Task(
        key="rozum-ciag", domain="rozumowanie", level=2,
        title="Wykrycie reguły ciągu",
        prompt=(
            "Ciąg: 2, 6, 12, 20, 30, ?. Jaka jest następna liczba i na jakiej zasadzie?\n"
            "Format: `Następna: <liczba>` w pierwszej linii, uzasadnienie w drugiej."
        ),
        max_tokens=250,
        # prompt wymaga uzasadnienia w drugiej linii — gołe „42” nie jest odpowiedzią
        evaluator=_sequence,
        expect="Następna: 42.\nKażdy wyraz to n·(n+1) — kolejne różnice między wyrazami rosną o 2 (6−2=4, 12−6=6, 20−12=8, 30−20=10).",
    )
]


def fill() -> None:
    register(_T)
