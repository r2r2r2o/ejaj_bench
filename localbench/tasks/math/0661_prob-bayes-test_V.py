# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-bayes-test
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""prob-bayes-test — Prawdopodobieństwo: twierdzenie Bayesa

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.tasks import Task, register

_REFERENCE = "P(chora|+) = 16,7%"
_POSTERIOR = re.compile(
    r"P[ \t]*\([ \t]*chora[ \t]*\|[ \t]*\+[ \t]*\)[ \t]*=[ \t]*([0-9]+[.,][0-9]+)[ \t]*%",
    re.I,
)


def _bayes(text: str) -> tuple[float, str]:
    match = _POSTERIOR.fullmatch((text or "").strip())
    if not match:
        return 0.0, "wymagany jeden wynik w formacie P(chora|+) = <liczba>%"
    # 0,0099 / 0,0594 = 1/6; po zaokrągleniu liczy się dokładnie 16,7%.
    whole, fractional = match[1].replace(",", ".").split(".")
    correct = whole.lstrip("0") == "16" and fractional.rstrip("0") == "7"
    return (1.0, "16,7%") if correct else (0.0, "oczekiwano 16,7%")

_T: list[Task] = [
    Task(key="prob-bayes-test", domain="prawdopodobienstwo", level=5, lang="pl", title="Prawdopodobieństwo: twierdzenie Bayesa",
         prompt=("Choroba występuje u 1% populacji. Test ma czułość 99% i swoistość 95%. Jaka jest szansa, że "
                 "osoba z wynikiem dodatnim jest chora? Podaj wynik w procentach (zaokrąglij do 0,1). "
                 "Format: `P(chora|+) = <liczba>%`."),
         max_tokens=550,
         evaluator=lambda t, _=(""): _bayes(t),
         expect=_REFERENCE, solution=_REFERENCE)
]


def fill() -> None:
    register(_T)
