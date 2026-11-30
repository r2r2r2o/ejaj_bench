# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=zagadka-krzesla
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""zagadka-krzesla — Zagadka: spotkanie w drodze

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _eval_fly(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "").lower()
    # Treść zadania zawiera „75 km/h" (prędkość muchy), więc SAMA LICZBA 75 nie może
    # być dowodem — trzeba ją podać jako DYSTANS muchy: po „Mucha:" albo przy „km".
    m = _re.search(r"mucha\s*:?\s*\**?\s*(\d+(?:[.,]\d+)?)", body)
    if m and abs(float(m.group(1).replace(",", ".")) - 75.0) < 1e-6:
        return 1.0, "75 km — poprawnie (czas do zderzenia 1 h × 75 km/h)"
    if _re.search(r"(?:przeleci|przelatuje|przeleciała|przeleciala|lącznie|łącznie)\D{0,12}75", body):
        return 1.0, "75 km — poprawnie (wielkość opisana słownie)"
    return 0.0, f"oczekiwano 75 km jako DYSTANSU muchy, jest: {text.strip()[:80]!r}"

_T: list[Task] = [
    Task(
        key="zagadka-krzesla", domain="logika", level=3, lang="pl", tags=["zagadka"],
        title="Zagadka: spotkanie w drodze",
        prompt=(
            "Dwa pociągi dzieli 100 km, jadą naprzeciw siebie po 50 km/h. Mucha startuje z pierwszego pociągu "
            "i leci do drugiego z prędkością 75 km/h, zawraca i tak w kółko, aż pociągi się zderzą. "
            "Ile kilometrów przeleci mucha? Format: `Mucha: <liczba> km`."
        ),
        max_tokens=350,
        evaluator=lambda text, _r=(""): _eval_fly(text),
        expect="Mucha: 75 km",
    )
]


def fill() -> None:
    register(_T)
