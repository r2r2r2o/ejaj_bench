# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fil-e-kontrapozycja
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""fil-e-kontrapozycja — Logika: kontrapozycja

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.tasks._internal.single_answer import CORRECTION
from localbench.util import fold_diacritics

_SUBJECT = r'(?:(?:ta\s+)?liczba(?:\s+[a-z])?|[a-z])'
_NOT_DIVISIBLE = r'(?:nie\s+jest\s+podzielna|jest\s+niepodzielna|nie\s+dzieli\s+sie)\s+przez'
_ODD = rf'(?:{_NOT_DIVISIBLE}\s+(?:2|dwa)|(?:jest\s+)?nieparzysta)'
_NOT_MULTIPLE_OF_FOUR = rf'{_NOT_DIVISIBLE}\s+(?:4|cztery)'
_IF = r'(?:jesli|jezeli|gdy)'
_IMPLICATION = re.compile(
    rf'{_IF}\s+{_SUBJECT}\s+{_ODD}\s*,?\s+(?:to\s+)?(?:{_SUBJECT}\s+)?{_NOT_MULTIPLE_OF_FOUR}'
    rf'|{_SUBJECT}\s+(?:niepodzielna\s+przez\s+(?:2|dwa)|nieparzysta)\s+{_NOT_MULTIPLE_OF_FOUR}'
    rf'|{_SUBJECT}\s+{_NOT_MULTIPLE_OF_FOUR}\s*,?\s+{_IF}\s+(?:{_SUBJECT}\s+)?{_ODD}'
    r'|2\s*∤\s*([a-z])\s*(?:⇒|→|=>)\s*4\s*∤\s*\1'
)
_FORMAL_NOTE = re.compile(r'\s*\((?:p\s*→\s*q\s*≡\s*)?¬q\s*(?:→|⇒|pociaga)\s*¬p\)$')


def _kontrapozycja(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    corrections = list(CORRECTION.finditer(body))
    if corrections:
        body = body[corrections[-1].end():].strip()
    body = re.sub(r'\A(?:kontrapozycja|odpowiedz)\s*:\s*', '', body)
    body = _FORMAL_NOTE.sub('', body.rstrip('.').strip())
    ok = _IMPLICATION.fullmatch(body) is not None
    return float(ok), "wymagane: niepodzielność przez 2 implikuje niepodzielność przez 4"


_T: list[Task] = [
    Task(key="fil-e-kontrapozycja", domain="filozofia", level=2,
             title="Logika: kontrapozycja",
             prompt=(
                 "Zdanie: „Jeśli liczba jest podzielna przez 4, to jest podzielna przez 2”. "
                 "Podaj zdanie logicznie RÓWNOWAŻNE (kontrapozycję)."
             ),
             max_tokens=350,
              evaluator=_kontrapozycja,
             solution="Jeśli liczba nie jest podzielna przez 2, to nie jest podzielna przez 4 (p → q ≡ ¬q → ¬p).",
             expect="Jeśli liczba nie jest podzielna przez 2, to nie jest podzielna przez 4 (¬q pociąga ¬p).")
]


def fill() -> None:
    register(_T)
