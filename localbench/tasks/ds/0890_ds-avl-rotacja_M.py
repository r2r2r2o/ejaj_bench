# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-avl-rotacja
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
"""ds-avl-rotacja — Struktury: rotacja AVL

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _avl(text: str) -> tuple[float, str]:
    low = (text or "").lower()
    root_ok = bool(re.search(r"korze[ńn]\w*\s*[:=]?\s*20\b", low)) or bool(re.search(r"\b20\b", low))
    rot_ok = ("prawo" in low or "right" in low or "ll" in low or "w prawo" in low) and \
             not re.search(r"lew\w*\s+rotacj", low)
    score = 0.5 * root_ok + 0.5 * rot_ok
    return round(score, 2), f"korzeń=20 {'ok' if root_ok else 'NIE'} | rotacja w prawo {'ok' if rot_ok else 'NIE'}"

_T: list[Task] = [
    Task(key="ds-avl-rotacja", domain="struktury_danych", level=3, lang="pl",
         title="Struktury: rotacja AVL",
         prompt=("Do pustego drzewa AVL wstawiasz 30, 20, 10. Jaką wartość ma korzeń po rebalansowaniu "
                 "i jaka rotacja została wykonana? Format: `Korzeń: X, rotacja: <nazwa>`."),
         max_tokens=350,
         evaluator=lambda t, _=(""): _avl(t),
         expect="Korzeń: 20, rotacja: w prawo (LL) — niezbalansowanie po lewej stronie lewego poddrzewa.")
]


def fill() -> None:
    register(_T)
