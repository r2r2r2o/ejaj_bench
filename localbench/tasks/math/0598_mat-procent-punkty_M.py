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

from localbench.tasks import Task, register
import re

def _pp(text: str) -> tuple[float, str]:
    raw = text or ""
    body = raw.lower()
    # Wcześniej `"1" in body` dawało 0.33 za samo „123”: punkt za liczbę, której nie ma.
    # Teraz każda liczba musi stać jako OSOBNA liczba. Dodatkowo „1” liczy się tylko
    # w pobliżu „p.p.”/„punktu”, bo samo „1” pojawia się w treści zadania (4% → 5%).
    ma_1_pp = bool(re.search(r"(?<![\d.,])1(?![\d]|[.,]\d)\s*(p\.?\s*p\.?|punkt)", body))
    # Dopuszczamy oba kierunki zapisu, również format podany w zadaniu.
    m = re.search(r"p\.?\s*p\.?\s*[:=]\s*([+-]?\d+(?:[.,]\d+)?)", body)
    if m:
        ma_1_pp = float(m.group(1).replace(",", ".")) == 1
    relative = re.search(r"\bprocent\s*[:=]\s*([+-]?\d+(?:[.,]\d+)?)\s*%", body)
    has_25 = (float(relative.group(1).replace(',', '.')) == 25 if relative
              else bool(re.search(r'(?<![\d.,])25(?:[.,]0+)?\s*%', body)))
    checks = {
        "1 p.p.": ma_1_pp,
        "25%": has_25,
        "wyjaśnienie": any(k in body for k in ("p.p", "punkt", "względ", "wzgled")),
    }
    score = sum(checks.values()) / len(checks)
    # Obie wartości są wymagane: 25% i słowo „punkt” nie mogą maskować
    # błędnie przypisanej liczby punktów procentowych.
    if not checks['1 p.p.'] or not checks['25%']:
        score = min(score, .5)
    return score, " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(key="mat-procent-punkty", domain="matematyka", level=3, lang="pl", title="Pułapka: punkty procentowe",
         prompt=("Oprocentowanie wzrosło z 4% do 5%. O ile wzrosło: w punktach procentowych i o ile procent? "
                 "Format: `p.p.: X, procent: Y%`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _pp(t),
         expect="p.p.: 1, procent: 25% (wzrost o 1 p.p., czyli o 25% wartości względnej).")
]


def fill() -> None:
    register(_T)
