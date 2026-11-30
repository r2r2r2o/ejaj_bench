# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logika-ryzyko
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""logika-ryzyko — Wnioskowanie probabilistyczne

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(
        key="logika-ryzyko", domain="logika", level=3,
        title="Wnioskowanie probabilistyczne",
        prompt=(
            "Choroba występuje u 1% populacji. Test ma czułość 99% i swoistość 95%.\n"
            "Wynik testu jest pozytywny. Jakie jest P(chory | pozytywny)? Podaj wartość w procentach "
            "z dokładnością do 1 miejsca po przecinku oraz jeden komentarz o interpretacji."
        ),
        max_tokens=650,
        # Tolerancja 0,6 była pomyłką: skala 0,167% mieściła się w niej każda liczba
        # z przedziału 0–0,77, więc odpowiedź „0” dostawała pełny punkt. Odpowiedź ma
        # podać PROCENT z dokładnością do 0,1, więc dopuszczamy 16,6–16,8 oraz 0,166–0,168.
        evaluator=number_is(16.7, tol=0.049),
        expect="16.7% (0.0099 / (0.0099+0.0495))",
    )
]


def fill() -> None:
    register(_T)
