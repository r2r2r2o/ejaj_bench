# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-test-ab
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
"""stat-test-ab — Statystyka: wyniki testu A/B

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="stat-test-ab", domain="statystyka", level=3, lang="pl", title="Statystyka: wyniki testu A/B",
         prompt=("Wariant A: 1000 użytkowników, konwersja 10%. Wariant B: 1000, konwersja 10,5%. Czy to "
                 "wystarczający dowód, że B jest lepszy? Wyjaśnij w 3 zdaniach (istotność, przedział ufności)."),
         max_tokens=400,
         evaluator=kw([("brak istotności", ["nieistotn", "istotnoś", "istotnos", "błąd", "blad", "szum", "losow"]),
                       ("przedział", ["przedział", "przedzial", "confidence", "interval", "ufności", "ufnosci"]),
                       ("wielkość próby", ["prób", "prob", "1000", "mała", "mala", "wielkość", "wielkosc"])]),
         expect="Nie — różnica B−A to 0,5 p.p. z SE ≈ 1,36 p.p. (niezależne grupy), więc 95% przedział "
                "dla różnicy obejmuje zero: brak istotnej przewagi. Nakładanie się przedziałów brzegowych to "
                "za słaby argument — liczy się bezpośredni test różnicy dwóch proporcji. Trzeba większej próby, "
                "by wykryć tak małą różnicę.")
]


def fill() -> None:
    register(_T)
