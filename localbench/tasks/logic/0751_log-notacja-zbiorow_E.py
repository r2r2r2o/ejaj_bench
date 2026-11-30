# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=log-notacja-zbiorow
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""log-notacja-zbiorow — Logika: kwantyfikatory i zbiory

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

_INTS = re.compile(r"\d+")

def _int_set(text: str) -> set[int]:
    return {int(x) for x in _INTS.findall(text or "")}

def _sets(text: str) -> tuple[float, str]:
    """Każda etykieta ma własne, jawnie ograniczone pole zbioru."""
    body = text or ""
    checks = [(r"(?<![|\w])A\s*∩\s*B(?!\s*\|)", {4, 5, 6}, "A∩B"),
              (r"A\s*∪\s*B", set(range(1, 9)), "A∪B"),
              (r"A\s*[∖\\-]\s*B", {1, 2, 3}, "A∖B")]
    hits, notes = 0, []
    for label, want, name in checks:
        m = re.search(label + r"\s*[:=]\s*\{([^{}]*)\}", body, re.I)
        content = m.group(1) if m else ""
        valid = bool(m and re.fullmatch(r"\s*\d+(?:\s*[,;]\s*\d+)*\s*", content))
        ok = bool(valid and _int_set(content) == want)
        hits += ok
        notes.append(f"{name}={'ok' if ok else 'NIE'}")
    m = re.search(r"\|\s*A\s*∩\s*B\s*\|\s*[:=]\s*(\d+)(?!\d)", body, re.I)
    card = bool(m and int(m.group(1)) == 3)
    return (hits + card) / 4, " | ".join(notes) + f" | |A∩B|={'ok' if card else 'NIE'}"

_T: list[Task] = [
    Task(key="log-notacja-zbiorow", domain="logika", level=2, lang="pl",
         title="Logika: kwantyfikatory i zbiory",
         prompt=("Zbiór A = {1,2,3,4,5,6}, B = {4,5,6,7,8}. Podaj A∩B, A∪B, A∖B i |A∩B|. "
                 "Format: `A∩B: {...}, A∪B: {...}, A∖B: {...}, |A∩B|: n`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _sets(t),
         expect="A∩B: {4,5,6}, A∪B: {1,2,3,4,5,6,7,8}, A∖B: {1,2,3}, |A∩B|: 3.")
]


def fill() -> None:
    register(_T)
