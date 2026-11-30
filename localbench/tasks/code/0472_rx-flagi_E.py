# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rx-flagi
# verifier_kind=consistency
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""rx-flagi — Regex: flagi

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw
import re

_T: list[Task] = [
    Task(key="rx-flagi", domain="regex", level=2, lang="pl", title="Regex: flagi",
         prompt=("Co robią flagi `re.IGNORECASE`, `re.MULTILINE` i `re.DOTALL`? Podaj po jednym zdaniu, "
                 "a dla `re.MULTILINE` podaj, jak zmienia działanie `^` i `$`."),
         max_tokens=300,
         evaluator=kw([("ignor", ["wielkoś", "wielkos", "case", "ignor"]),
                       ("multiline", ["każdej linii", "kazdej linii", "początku linii", "poczatku linii",
                                      "koniec każdej", "multiline"]),
                       ("dotall", ["nowej linii", "nowa linia", "znak nowej", "dotall", "wszystkie znaki"])]),
         expect="IGNORECASE: ignoruje wielkość liter. MULTILINE: ^ i $ dopasowują początek/koniec każdej linii, "
                "nie całego stringa. DOTALL: `.` dopasowuje też znak nowej linii.")
]


def fill() -> None:
    register(_T)
