# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=zagadka-swiece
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
"""zagadka-swiece — Zagadka: świece i przeciąg

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _eval_candles(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    # Treść zadania mówi „Wieczorem zostało 5 świec" i „Odpowiedz `Rano: <liczba>`",
    # więc ani „5", ani „5 świec" nie są odpowiedzią — dowodem jest DOPIERO
    # „Rano: 5" (odpowiedź na pytanie) plus uzasadnienie o zgaszonych świecach.
    m = re.search(r"rano\s*:?\s*\**?\s*(\d+)", body)
    has_reason = any(k in body for k in ("zgasł", "zgasl", "spalił", "spalil", "zgasił",
                                         "nie palą", "nie spalil", "nie spalił"))
    if not m:
        return 0.0, "brak odpowiedzi w formacie Rano: <liczba>"
    value = int(m.group(1))
    if value == 5 and has_reason:
        return 1.0, "5 + poprawne uzasadnienie (zgaszone świece ocalały)"
    if value == 5:
        return 0.66, "dobra liczba, brak uzasadnienia (zgaszone świece nie spłonęły)"
    return 0.0, f"oczekiwano 5 (zgaszone), jest {text.strip()[:80]!r}"

_T: list[Task] = [
    Task(
        key="zagadka-swiece", domain="logika", level=2, lang="pl", tags=["zagadka"],
        title="Zagadka: świece i przeciąg",
        prompt=(
            "W pokoju pali się 10 świec. Przez okno zdmuchnęło 3 świece, a potem jeszcze 2. Wieczorem zostało "
            "5 świec. Ile świec zostało rano? Odpowiedz `Rano: <liczba>` i uzasadnij jednym zdaniem."
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _eval_candles(text),
        expect="Rano: 5 — zostały tylko świece, które zgasły (5 sztuk); pozostałe spaliły się do końca.",
    )
]


def fill() -> None:
    register(_T)
