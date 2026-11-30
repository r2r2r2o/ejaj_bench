# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logika-sylogizm
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""logika-sylogizm — Sylogizm poprawny

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import matches, Task, register

_T: list[Task] = [
    Task(
        key="logika-sylogizm", domain="logika", level=1,
        title="Sylogizm poprawny",
        prompt=(
            "Przesłanki: (1) Każde zwierzę z tej zagrody to ssak. (2) Żaden ssak nie jest gadem.\n"
            "Wniosek: żadne zwierzę z tej zagrody nie jest gadem — czy jest poprawny logicznie?\n"
            "Format: `Tak` albo `Nie`, potem jedno zdanie uzasadnienia."
        ),
        max_tokens=200,
        # odpowiedź może przyjść w bloku kodu (```python Tak ... ```) — wtedy „Tak"
        # nie stoi na samym początku tekstu; pozwalamy na wiodące ogrodzenie
        evaluator=matches(r"^(?:\s*```[a-z]*)?\s*tak\b"),
        expect="Tak",
    )
]


def fill() -> None:
    register(_T)
