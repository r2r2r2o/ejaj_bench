# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-zakaz
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":800,"typ":"string","wynik_pole":"wynik"}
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
"""instr-zakaz — Zakazana litera (e)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _forbidden_letter(text: str, forbidden_chars: str) -> tuple[float, str]:
    import re

    words = re.findall(r"[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż]+", text or "")
    if len(words) < 3:
        return 0.0, f"za mało słów ({len(words)})"
    bad = sorted({ch for ch in text if ch in forbidden_chars})
    if bad:
        return 0.0, f"użyto zakazanej litery {bad}: {text.strip()[:70]!r}"
    if not any("kot" in w.lower() for w in words):
        return 0.5, "brak słowa o kotach"
    sentences = [fragment for fragment in re.split(r"[.!?]+", text or "") if re.search(r"[^\W\d_]", fragment)]
    if len(sentences) != 1:
        return 0.0, "wymagane jedno zdanie"
    return 1.0, "ok"

_T: list[Task] = [
    Task(
        key="instr-zakaz", domain="instrukcje", level=2,
        title="Zakazana litera (e)",
        prompt=(
            "Napisz jedno krótkie zdanie o kotach. Zakaz: bez litery `e` i `ę`. Zdanie musi mieć ≥3 słowa."
        ),
        max_tokens=200,
        expect="Kot chodzi po dachu.",
        evaluator=lambda text, _r=(""): _forbidden_letter(text, "eęEĘ"),
    )
]


def fill() -> None:
    register(_T)
