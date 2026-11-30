# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logo-pulapka-kat
# verifier_kind=consistency
# execution_requirement=none
# capability_group=web_api_formaty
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
"""logo-pulapka-kat — Pułapka: zły kąt w pętli

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _trap_angle(text: str) -> tuple[float, str]:
    import re

    from localbench.util import numbers

    low = (text or "").lower()
    if len(low.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    if re.match(r"\s*(tak|yes)\b", low):
        return 0.0, "błędnie: figura się nie zamknie (4 · 45° = 180°, nie 360°)"
    no = bool(re.search(r"\bnie\b", low))
    found = numbers(text or "")
    has90 = any(abs(v - 90) < 1e-9 for v in found)
    has180 = any(abs(v - 180) < 1e-9 for v in found)
    has360 = any(abs(v - 360) < 1e-9 for v in found)
    # F0451: 90° ma być WYMAGANYM skrętem na bok, a 180° SUMĄ ORYGINAŁU
    # (4 × 45°) — gołe liczby premiowały „oryginał daje 360°”.
    _turn_ctx = ["skręt", "skret", "obrót", "obrot", "kąt", "kat", "potrzeb",
                 "wymaga", "powini", "na bok", "każd", "kazd", "rt"]
    turn_ok = has90 and any(c in low for c in _turn_ctx)
    _orig_ctx = ["oryginał", "oryginal", "program", "tylko", "zamiast",
                 "nie domyka", "nie zamyka", "nie domknie", "nie zamknie",
                 "za mało", "za malo", "4×45", "4x45", "4 · 45", "4 * 45",
                 "4 boki", "cztery boki", "dany", "podany"]
    orig_ok = has180 and any(c in low for c in _orig_ctx)
    score = 0.34 * no + 0.33 * turn_ok + 0.33 * orig_ok
    if has360 and not has180:
        # 360° bez 180°: suma poprawki podana zamiast sumy oryginału (albo błąd
        # „oryginał daje 360°") — odpowiedź nie liczy obrotu danego programu.
        score *= 0.5
    return round(score, 2), (f"nie={'ok' if no else 'NIE'} | kąt 90={'ok' if turn_ok else 'NIE'} | "
                             f"suma oryginału 180={'ok' if orig_ok else 'NIE'}")

_T: list[Task] = [
    Task(key="logo-pulapka-kat", domain="logo", level=2, lang="pl", tags=["edge"],
         title="Pułapka: zły kąt w pętli",
         prompt=("Czy program `repeat 4 [ fd 100 rt 45 ]` narysuje zamknięty kwadrat? Odpowiedz tak/nie "
                 "i wyjaśnij jednym zdaniem, jaki kąt jest potrzebny i ile obrotu łącznie wykona żółw."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _trap_angle(t),
         expect="Nie — po 4 bokach żółw obróci się tylko o 180°, a kwadrat wymaga skrętu 90° (łącznie 360°).")
]


def fill() -> None:
    register(_T)
