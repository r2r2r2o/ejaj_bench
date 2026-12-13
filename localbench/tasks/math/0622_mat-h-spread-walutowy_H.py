# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-h-spread-walutowy
# verifier_kind=rubric_judge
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
"""mat-h-spread-walutowy — Matematyka: kantor skupuje po 3,90, sprzedaje po 4,10 (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_NUM = r'(\d+(?:[.,]\d+)?)'
_PLN = re.compile(r'(?<![\d.,/])' + _NUM + r'\s*(?:zl\b|pln\b|zlotych\b|zlote\b)')
_PERCENT = re.compile(r'(?<![\d.,/])' + _NUM + r'\s*(?:%|procent\w*)')
# Dane i wyniki pośrednie: kwota, kursy, kwota po wymianie, euro.
_GIVEN_PLN = {1000.0, 3.9, 4.1, 951.22, 951.2, 951.0}
_APPROX = re.compile(r'(?:okolo|ok\.|~|≈|prawie|niemal)\s*$')
_ALTERNATIVE = re.compile(r'^\s*(?:\w+\s*)?(?:lub|albo|or|ewentualnie)\b')


def _value(match: re.Match) -> float:
    return float(match.group(1).replace(',', '.'))


def _spread_loss(text: str, _ref: str = '') -> tuple[float, str]:
    """Dwie części po 0,5: strata 48,78 zł i 4,88% kwoty. Rozstrzyga ostatnia podana kwota
    w złotych (poza danymi i wynikami pośrednimi) i ostatni procent; alternatywa przy niej daje 0."""
    body = fold_diacritics(presentation_text(text)).casefold().replace('−', '-')
    amounts = [m for m in _PLN.finditer(body) if _value(m) not in _GIVEN_PLN]
    percents = [m for m in _PERCENT.finditer(body) if _value(m) != 100.0]

    def ok(found, target: float, tol: float, coarse: float | None = None) -> bool:
        if not found:
            return False
        last = found[-1]
        if _ALTERNATIVE.search(body[last.end():last.end() + 20]) or re.search(
                r'(?:lub|albo|or)\s*$', body[max(0, last.start() - 12):last.start()]):
            return False
        value = _value(last)
        if abs(value - target) <= tol:
            return True
        return coarse is not None and value == coarse and bool(_APPROX.search(body[max(0, last.start() - 12):last.start()]))

    parts = {'strata 48,78 zł': ok(amounts, 48.78, 0.03, coarse=49.0), 'strata 4,88%': ok(percents, 4.878, 0.03)}
    return sum(parts.values()) / 2, ', '.join(f'{k}: {"tak" if v else "nie"}' for k, v in parts.items())

_T: list[Task] = [
    Task(key="mat-h-spread-walutowy", domain="matematyka",
             level=4, tags=["edge"],
             title="Matematyka: kantor skupuje po 3,90, sprzedaje po 4,10 (H)",
             prompt=(
                 "Kantor skupuje euro po 3,90 zł i sprzedaje po 4,10 zł. Klient wymienia 1000 zł "
                 "na euro, a chwilę później wymienia je z powrotem na złote. Student liczy, że "
                 "„kurs się znosi, bo 4,10 / 3,90 to prawie 1, więc strata jest minimalna”. "
                 "Ile złotych naprawdę stracił klient i jaki to procent?"
             ),
             max_tokens=850,
             evaluator=_spread_loss,
             solution=(
                 "Klient kupuje 1000 / 4,10 ≈ 243,90 euro. Następnie sprzedaje je "
                 "za 1000 × 3,90 / 4,10 ≈ 951,22 zł. Strata wynosi 48,78 zł, "
                 "czyli około 4,88% kwoty początkowej. Powodem jest różnica kursów "
                 "kupna i sprzedaży (spread)."
             ),
             expect="Strata około 48,78 zł, czyli 4,88% kwoty początkowej.")
]


def fill() -> None:
    register(_T)
