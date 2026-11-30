# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=alg-plecak-has_num
# verifier_kind=consistency
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""alg-plecak-has_num — Algorytmy: problem plecaka (0/1)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _knapsack(text: str) -> tuple[float, str]:
    import re
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or '').lower())
    values = re.findall(r'\bwartosc\s*[:=]\s*([+-]?\d+)(?!\d|[.,]\d)', body)
    value_ok = bool(values) and all(v == '9' for v in values)
    selection = re.search(r'\bprzedmioty\s*[:=]?\s*([^;\n:.]+)', body)
    segment = selection.group(1) if selection else ''
    pairs = {(int(x), int(y)) for x, y in re.findall(r'\(\s*(\d+)\s*,\s*(\d+)\s*\)', segment)}
    numeric = re.search(r'\b(?:2\s*(?:i|oraz|,)\s*3|3\s*(?:i|oraz|,)\s*2)\b', segment)
    words = (re.search(r'\bdrug\w*\b', segment) and re.search(r'\btrzeci\w*\b', segment)
             and not re.search(r'\b(?:pierwsz|czwart)\w*\b', segment))
    items_ok = pairs == {(3, 4), (4, 5)} or bool(not pairs and (words or (numeric and re.findall(r'\d+', segment) in [['2', '3'], ['3', '2']])))
    return (1.0 if value_ok and items_ok else 0.0), f'wartosc={value_ok} | przedmioty={items_ok}'

_T: list[Task] = [
    Task(key="alg-plecak-has_num", domain="algorytmy", level=3, lang="pl",
         title="Algorytmy: problem plecaka (0/1)",
         prompt=("Plecak o pojemności 7. Przedmioty (waga, wartość): (1,1), (3,4), (4,5), (5,7). "
                 "Podaj maksymalną wartość i które przedmioty wybierasz. Format: `Wartość: X, przedmioty: ...`."),
         max_tokens=350,
         evaluator=lambda t, _=(""): _knapsack(t),
         expect="Wartość: 9 — przedmioty (3,4) i (4,5): waga 7, wartość 9.")
]


def fill() -> None:
    register(_T)
