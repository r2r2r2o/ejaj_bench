# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-procent-punkty
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""mat-procent-punkty — Pułapka: punkty procentowe

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from fractions import Fraction

from localbench.answer_fields import presentation_text, scalar
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_NUM = r'([+-]?\d{1,6}(?:[.,]\d{1,6})?)'
# Przytoczenie danych z polecenia („z 4% do 5%”) nie jest deklaracją wyniku.
_GIVEN = re.compile(r'\bz\s*4\s*%?\s*(?:do|na|->|→)\s*5\s*%|\b4\s*%\s*(?:->|→)\s*5\s*%')
_PP = re.compile(r'\bp\.?\s*p\.?\s*[:=]\s*' + _NUM + r'|' + _NUM +
                 r'\s*(?:p\.\s*p\.?|pp\b|punkt\w*)')
_REL = re.compile(r'(?:\bprocent\s*[:=]|\bo|=|\bczyli|\bto|\bwynosi|\bwzrost\w*\s+o)\s*' + _NUM + r'\s*%')


def _claims(pattern: re.Pattern, body: str) -> list[Fraction | None]:
    values = []
    for match in pattern.finditer(body):
        raw = next(group for group in match.groups() if group is not None)
        before = body[max(0, match.start() - 14):match.start()]
        if re.search(r'\b(?:nie|zamiast)\b[^,;]*$', before):
            continue  # jawnie odrzucona alternatywa
        after = body[match.end():match.end() + 12]
        values.append(None if re.match(r'\s*(?:lub|albo|czy|or)\b', after) else scalar(raw))
    return values


def _pp(text: str, _ref: str = '') -> tuple[float, str]:
    """Dwie niezależne wartości: różnica w punktach procentowych i zmiana względna.

    Każda deklaracja wartości (etykieta z formatu albo „o N p.p.”/„o N%”) musi się
    zgadzać; druga, sprzeczna deklaracja lub alternatywa unieważnia tylko swoją część.
    """
    body = _GIVEN.sub(' ', fold_diacritics(presentation_text(text)).casefold())
    pp = _claims(_PP, body)
    rel = _claims(_REL, body)
    ok_pp = bool(pp) and all(value == 1 for value in pp)
    ok_rel = bool(rel) and all(value == 25 for value in rel)
    return (ok_pp + ok_rel) / 2, f"1 p.p.={'ok' if ok_pp else 'NIE'} | 25%={'ok' if ok_rel else 'NIE'}"


_T: list[Task] = [
    Task(key="mat-procent-punkty", domain="matematyka", level=3, lang="pl", title="Pułapka: punkty procentowe",
         prompt=("Oprocentowanie wzrosło z 4% do 5%. O ile wzrosło: w punktach procentowych i o ile procent? "
                 "Format: `p.p.: X, procent: Y%`."),
         max_tokens=300,
         evaluator=_pp,
         expect="p.p.: 1, procent: 25% (wzrost o 1 p.p., czyli o 25% wartości względnej).")
]


def fill() -> None:
    register(_T)
