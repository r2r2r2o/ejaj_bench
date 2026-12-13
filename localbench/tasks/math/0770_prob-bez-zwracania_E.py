# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-bez-zwracania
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
"""prob-bez-zwracania — Prawdopodobieństwo: losowanie bez zwracania

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from fractions import Fraction

from localbench.answer_fields import normalize_tex_fractions, presentation_text, scalar
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_VALUE = Fraction(5, 14)
_DECL = re.compile(r'(?:\bp\b(?:\s*\([^()]{0,40}\))?|\bodpowiedz\b|\bwynik\b|\bprawdopodobienstwo\b[^.;\n=:]{0,50}?'
                   r'(?:\bwynosi|\bto))\s*[:=]?\s*')
_TOKEN = re.compile(r'\s*([+-]?\d{1,40}(?:[.,]\d{1,40})?(?:\s*/\s*\d{1,40})?\s*%?)')


def _segment_ok(segment: str) -> bool | None:
    """True/False dla wartości; None dla kroku rachunku (np. 5/8 · 4/7)."""
    segment = segment.strip()
    if re.search(r'[·×*+]|\bx\b', segment):
        return None
    match = _TOKEN.match(segment)
    if not match or re.match(r'\s*(?:lub|albo|czy|or)\b', segment[match.end():]):
        return False
    token = match[1].replace(' ', '')
    value = scalar(token)
    if value is None:
        return False
    if '/' in token:
        return value == _VALUE
    places = len(re.split(r'[.,]', token.rstrip('%'))[1]) if re.search(r'[.,]', token) else 0
    places += 2 if token.endswith('%') else 0
    return abs(value - _VALUE) <= Fraction(1, 2 * 10 ** places)


def _probability(text: str, _ref: str = '') -> tuple[float, str]:
    """Każda deklaracja `P = …` (także łańcuch równości) musi dawać 5/14.

    Ułamek musi być równy dokładnie; przybliżenie dziesiętne lub procentowe musi
    się zgadzać z dokładnością do podanej liczby miejsc. Rachunek w nawiasie po
    wyniku nie jest deklaracją; alternatywa lub druga, inna deklaracja zeruje.
    """
    body = fold_diacritics(normalize_tex_fractions(presentation_text(text))).casefold()
    if scalar(body) is not None:
        return float(scalar(body) == _VALUE), 'sama wartość'
    verdicts = []
    for match in _DECL.finditer(body):
        tail = re.split(r'[\n;(]|\.(?!\d)|,\s(?!\d)', body[match.end():], maxsplit=1)[0]
        if not re.match(r'[+-]?\d', tail):
            continue  # np. „wynika, że…”: to nie deklaracja wyniku
        steps = [_segment_ok(part) for part in re.split(r'[=≈]', tail)]
        values = [step for step in steps if step is not None]
        if values:
            verdicts.append(all(values))
    ok = bool(verdicts) and all(verdicts)
    return float(ok), f'oczekiwano P = 5/14; deklaracje: {verdicts}'


_T: list[Task] = [
    Task(key="prob-bez-zwracania", domain="prawdopodobienstwo", level=2, lang="pl",
         title="Prawdopodobieństwo: losowanie bez zwracania",
         prompt=("W koszu jest 5 kul czerwonych i 3 niebieskie. Losujesz 2 kule bez zwracania. Ile wynosi "
                 "prawdopodobieństwo, że obie są czerwone? Format: `P = <ułamek>`."),
         max_tokens=700,
         evaluator=_probability,
         expect="P = 5/14 (5/8 · 4/7).")
]


def fill() -> None:
    register(_T)
