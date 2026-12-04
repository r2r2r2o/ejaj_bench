# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-procent-odwrotny
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1000,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=48449a14a4ff7d79
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""mat-procent-odwrotny — Matematyka: procent odwrotny

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from functools import wraps
import re

from localbench.answer_fields import presentation_text, scalar
from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_numeric = has_num(80, 0.001)
_AMOUNT = r'[+\-]?[0-9]{1,40}(?:[.,][0-9]{1,40})?'
_ZLOTY = r'(?:zł|zl|pln)\b'
_PRICE = re.compile(
    r'\b(?:cena\s*:|(?:poprawna\s+|pierwotna\s+)?cena(?:\s+przed podwyżką)?\s+(?:wynosiła|wynosi|to|była))'
    rf'[ \t]*(?:jednak[ \t]+)?({_AMOUNT})[ \t]*{_ZLOTY}', re.I,
)
_PRICE_LABEL = re.compile(r'\bcena\s*:', re.I)
_AFTER_RISE = re.compile(r'\bpo[ \t]+(?:podwyżce|podwyzce|wzroście|wzroscie)\b', re.I)
_PRICE_OPTION = re.compile(rf'[ \t]+(?:lub|albo|bądź)[ \t]+({_AMOUNT})(?![0-9]|[.,][0-9])', re.I)


@wraps(_numeric)
def _price(text: str, _ref: str = '') -> tuple[float, str]:
    body = presentation_text(text)
    found = False
    error = 'wymagana jedna poprawna cena początkowa w złotych'
    for clause in re.split(r'[;!?\n()]|[.,](?![0-9])|\s+(?:a|i|zaś)\s+(?=po podwyżce\b)', body, flags=re.I):
        if _AFTER_RISE.search(clause):
            continue
        claims = list(_PRICE.finditer(clause))
        labels = len(_PRICE_LABEL.findall(clause))
        if labels != sum(bool(_PRICE_LABEL.match(m[0])) for m in claims):
            return 0.0, error
        for claim in claims:
            found = True
            if scalar(claim[1]) != 80 or _PRICE_OPTION.match(clause, claim.end()):
                return 0.0, error
    if not found:
        return 0.0, error
    # Ostatnia jawna odpowiedź/ramka LaTeX nie może przeczyć poprawnej cenie.
    return _numeric(text)

_T: list[Task] = [
    Task(key="mat-procent-odwrotny", domain="matematyka", level=2, lang="pl", title="Matematyka: procent odwrotny",
         prompt=("Cena po podwyżce o 20% wynosi 96 zł. Jaka była cena przed podwyżką? "
                 "Format: `Cena: <kwota> zł`."),
         max_tokens=250,
         evaluator=_price,
         expect="Cena: 80 zł (x·1,2 = 96 → x = 80).")
]


def fill() -> None:
    register(_T)
