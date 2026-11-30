# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-korelacja
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""stat-korelacja — Pułapka: korelacja ≠ przyczynowość

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="stat-korelacja", domain="statystyka", level=3, lang="pl", title="Pułapka: korelacja ≠ przyczynowość",
         prompt=("Współczynnik korelacji Pearsona między sprzedażą lodów a utonięciami wynosi 0,85. Jak to "
                 "interpretować i co jest zmienną zakłócającą? Podaj 3 kluczowe punkty."),
         max_tokens=400,
         evaluator=kw([("korelacja nie przyczynowość", ["nie oznacza", "nie dowodzi", "korelacj", "przyczynow"]),
                       ("zmienna zakłócająca", ["zakłócaj", "zaklocaj", "temperatur", "upal", "lato"]),
                       ("ograniczenie pomiaru", ["obserwacyjn", "eksperyment", "randomiz", "losow"])]),
         expect="Silna dodatnia korelacja liniowa nie dowodzi przyczynowości. Zmienna zakłócająca: "
                "temperatura; w upał częściej kupuje się lody i częściej pływa.")
]


def fill() -> None:
    register(_T)
