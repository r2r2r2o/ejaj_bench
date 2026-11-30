# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-drzewo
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
"""prob-drzewo — Prawdopodobieństwo: drzewo decyzyjne

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import frac_or_dec

_T: list[Task] = [
    Task(key="prob-drzewo", domain="prawdopodobienstwo", level=3, lang="pl", title="Prawdopodobieństwo: drzewo decyzyjne",
         prompt=("Trzy urny: pierwsza ma 2 białe i 1 czarną, druga 1 białą i 2 czarne, trzecia 3 białe. "
                 "Losujemy urnę (prawdopodobieństwa równe), potem kulę. Jakie jest prawdopodobienstwo białej? "
                 "Format: `P(biała) = <ułamek>`."),
         max_tokens=1000,
         evaluator=frac_or_dec([0.6667], ["2/3", "4/6", "6/9"], tol=0.02),
         expect="P(biała) = (1/3)(2/3) + (1/3)(1/3) + (1/3)(1) = 2/9 + 1/9 + 3/9 = 6/9 = 2/3.")
]


def fill() -> None:
    register(_T)
