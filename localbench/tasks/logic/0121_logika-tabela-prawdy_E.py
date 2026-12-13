# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logika-tabela-prawdy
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
"""logika-tabela-prawdy — Tabela prawdy i tautologia

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_LABEL = re.compile(r'\btautologia\s*[:=]\s*(\w+)([^\n.;]*)')
_ALTERNATIVE = re.compile(r'^\s*(?:/|\b(?:lub|albo|czy|or)\b)')
_AND = r'(?:p\s*(?:∧|\^|&|\band\b|\bi\b)\s*q|koniunkcj\w*|poprzednik\w*)'
_REASONS = (
    # gdy p ∧ q prawdziwe, to p prawdziwe
    re.compile(r'(?:gdy|jesli|jezeli|skoro|kiedy|zawsze gdy)\s+' + _AND + r'[^.;]{0,40}prawdziw\w*[^.;]{0,40}'
               r'\bp\b[^.;]{0,25}(?:tez|rowniez|jest|musi|takze)'),
    # implikacja fałszywa tylko przy prawdziwym poprzedniku i fałszywym następniku — tu niemożliwe
    re.compile(r'(?:falszyw\w*|\b0\b)[^.;]{0,60}(?:tylko|jedynie)[^.;]{0,90}(?:niemozliw\w*|nie\s+moze|'
               r'nie\s+zachodzi|wyklucz\w*|sprzeczn\w*|nie\s+da\s+sie)'),
    re.compile(r'(?:niemozliw\w*|nie\s+moze|nie\s+da\s+sie)[^.;]{0,40}' + _AND + r'[^.;]{0,30}prawdziw\w*'
               r'[^.;]{0,40}\bp\b[^.;]{0,20}falszyw'),
    # tabela prawdy: wszystkie wiersze / wartościowania dają prawdę
    re.compile(r'(?:wszystki\w*|kazd\w*|dla\s+kazd\w*|we\s+wszystkich)[^.;]{0,40}(?:wiersz\w*|wartosciowan\w*|'
               r'przypadk\w*|kombinacj\w*|przypisan\w*)[^.;]{0,50}(?:prawd\w*|\b1\b|\btrue\b)'),
    # przekształcenie: ¬p ∨ ¬q ∨ p
    re.compile(r'(?:¬|~|!|\bnie\s*)p\s*(?:∨|\bv\b|\blub\b|\|)[^.;]{0,30}\bp\b|\bp\s*(?:∨|\bv\b|\blub\b|\|)\s*'
               r'(?:¬|~|!|\bnie\s*)p\b'),
)


def _eval_tautology(text: str) -> tuple[float, str]:
    """Werdykt przy ostatnim „Tautologia:” (0,5) i poprawne uzasadnienie przy werdykcie „tak” (0,5)."""
    body = fold_diacritics(presentation_text(text)).casefold()
    labels = list(_LABEL.finditer(body))
    if not labels:
        return 0.0, 'brak pola „Tautologia: tak/nie”'
    verdict, rest = labels[-1].group(1), labels[-1].group(2)
    if verdict != 'tak' or _ALTERNATIVE.search(rest):
        return 0.0, f'werdykt: {verdict}{rest.strip()[:20]}, oczekiwano jednoznacznego „tak”'
    reason = any(p.search(body) for p in _REASONS)
    return 0.5 + 0.5 * reason, f'tak=True, uzasadnienie={reason}'

_T: list[Task] = [
    Task(
        key="logika-tabela-prawdy", domain="logika", level=2,
        title="Tabela prawdy i tautologia",
        prompt=(
            "Zbadaj formułę: (p ∧ q) → p. Czy jest tautologią? Odpowiedz `Tautologia: tak/nie` "
            "i w jednym zdaniu uzasadnij."
        ),
        max_tokens=250,
        evaluator=lambda text, _r=(""): _eval_tautology(text),
        expect="Tautologia: tak, ponieważ jeśli p i q są prawdziwe, to p jest prawdziwe, więc implikacja zawsze daje prawdę.",
    )
]


def fill() -> None:
    register(_T)
