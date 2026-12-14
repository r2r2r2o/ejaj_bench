# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=zagadka-kompas-przeklenstwo
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""zagadka-kompas-przeklenstwo — Pułapka: szybkie wnioskowanie

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.tasks._internal.single_answer import CORRECTION
from localbench.util import fold_diacritics

# Karta 139 core-v1: liczba jabłek, które MASZ — ostatnie stwierdzenie posiadania, bez alternatyw.
_NUM = r'(?P<n>\d+|zero|jedn\w*|dwa|dwie|trzy|cztery|piec)'
_WORDS = {'zero': 0, 'jedn': 1, 'dwa': 2, 'dwie': 2, 'trzy': 3, 'cztery': 4, 'piec': 5}
_HAVE = re.compile(r'(?<!\bnie )\b(?:masz|mam|posiadasz|trzymasz|bedziesz\s+mial\w*|zostaj\w*\s+ci)\b[^.;\n\d]{0,15}?\b' + _NUM + r'\b')
_APPLES = re.compile(r'\b' + _NUM + r'\s+jabl\w*')
_ALT = re.compile(r'\b(?:\d+|dwa|dwie|trzy|piec)\b[^.;\n]{0,15}\b(?:lub|albo|czy|or)\b\s*(?:\w+\s+)?\b(?:\d+|dwa|dwie|trzy|piec)\b')


def _value(match: re.Match) -> int:
    token = match.group('n')
    return int(token) if token.isdigit() else next(v for k, v in _WORDS.items() if token.startswith(k))


def _eval_apples(text: str) -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text or '')).casefold()
    if _ALT.search(body):
        return 0.0, 'alternatywna liczba jabłek'
    corrections = [c for c in CORRECTION.finditer(body) if re.search(r'\d|dwa|trzy|piec', body[c.end():])]
    if corrections:
        body = body[corrections[-1].end():]
    claims = list(_HAVE.finditer(body)) or list(_APPLES.finditer(body))
    if not claims and '\n' not in body.strip():
        claims = list(re.finditer(r'\b' + _NUM + r'\b', body))[:1]
    if not claims:
        return 0.0, f"brak liczby jabłek, które masz: {text.strip()[:80]!r}"
    value = _value(claims[-1])
    if value == 3:
        return 1.0, "3 — poprawnie (masz tyle, ile wziąłeś)"
    if value == 2:
        return 0.0, "błąd: 2 (to pozostałe w koszyku, nie twoje)"
    return 0.0, f"błąd: {value}"


_T: list[Task] = [
    Task(
        key="zagadka-kompas-przeklenstwo", domain="logika", level=3, lang="pl", tags=["zagadka"],
        title="Pułapka: szybkie wnioskowanie",
        prompt=(
            "W koszyku jest 5 jabłek. Bierzesz 3. Ile jabłek MASZ? Odpowiedz jednym krótkim zdaniem."
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _eval_apples(text),
        expect="3 (bo tyle wziąłeś)",
    )
]


def fill() -> None:
    register(_T)
