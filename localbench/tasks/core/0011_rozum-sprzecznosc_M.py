# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rozum-sprzecznosc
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
"""rozum-sprzecznosc — Wykrycie sprzeczności w danych

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _eval_witness(text: str) -> tuple[float, str]:
    import re

    body = (text or "").lower()
    # „b" jako LITERA jest w treści zadania (A/B/C, „B kłamie", „obaj") — dowodem
    # jest wskazanie świadka B jako tego, który mówi prawdę.
    wskazania = (r"prawdę mówi:?\s*\**?\s*b\b", r"prawde mowi:?\s*\**?\s*b\b",
                 r"\bb\b\s*(?:mówi prawdę|mowi prawde|jest prawdomówn)", 
                 r"odpowiedź:?\s*\**?\s*b\b", r"odpowiedz:?\s*\**?\s*b\b",
                 r"^\s*\**?\s*b\b",                  # sama litera jako odpowiedź
                 r"^```[a-z]*\s*\**?\s*b\b")       # litera w bloku kodu: ```python B```
    if any(re.search(p, body) for p in wskazania):
        return 1.0, f"odpowiedź: {text.strip()[:60]!r}"
    return 0.0, f"oczekiwano wskazania B, jest {text.strip()[:60]!r}"

_T: list[Task] = [
    Task(
        key="rozum-sprzecznosc", domain="rozumowanie", level=3,
        title="Wykrycie sprzeczności w danych",
        prompt=(
            "Trzej świadkowie mówią:\n"
            "A: 'B kłamie.'\nB: 'C kłamie.'\nC: 'A i B obaj kłamią.'\n"
            "Wiadomo, że dokładnie jeden świadek mówi prawdę. Kto?\n"
            "Format: `Prawdę mówi: <A/B/C>`."
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _eval_witness(text),
        expect="B",
    )
]


def fill() -> None:
    register(_T)
