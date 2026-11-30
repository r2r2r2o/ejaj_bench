# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=log-negacja-zlozona
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1000,"typ":"string","wynik_pole":"wynik"}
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
"""log-negacja-zlozona — Logika: negacja zdania złożonego

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _demorgan(text: str) -> tuple[float, str]:
    low = (text or "").lower()
    if len(low.strip()) < 5:
        return 0.0, "pusta odpowiedź"
    first_ok = "nie pada" in low or "nie pada deszcz" in low or "brak deszczu" in low or "nie deszcz" in low
    second_ok = "nie jest zimno" in low or "nie jest zimno" in low or "brak zimna" in low
    joined = " lub " in low or " albo " in low or "∨" in low
    if first_ok and second_ok and joined:
        return 1.0, "poprawnie: nie pada deszcz lub nie jest zimno"
    if first_ok and second_ok and (" i " in low):
        return 0.0, "użyto koniunkcji zamiast alternatywy (prawo de Morgana)"
    return 0.0, "niepoprawna negacja"

_T: list[Task] = [
    Task(key="log-negacja-zlozona", domain="logika", level=2, lang="pl",
         title="Logika: negacja zdania złożonego",
         prompt=("Zapisz negację zdania „Pada deszcz i jest zimno” w postaci bez słowa „nie” na początku "
                 "(użyj praw de Morgana). Format: `Negacja: <zdanie>`."),
         max_tokens=250,
         evaluator=lambda t, _=(""): _demorgan(t),
         expect="Negacja: nie pada deszcz lub nie jest zimno.")
]


def fill() -> None:
    register(_T)
