# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-ps-stdout
# verifier_kind=consistency
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""linux-ps-stdout — Linux: stdout / stderr / exit

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-ps-stdout", domain="linux", level=1, lang="pl", title="Linux: stdout / stderr / exit",
         prompt=("Co robią `>`, `>>`, `2>`, `2>&1` i `$?`? Podaj po jednym zdaniu na każde, w jednej linii każdy "
                 "punkt, format `X: opis`."),
         max_tokens=350,
         evaluator=kw([(">", ["nadpis", "obcina", "zastęp", "zastep", "tworzy"]),
                       (">>", ["dopis", "dodaje", "append", "na końcu", "na koncu"]),
                       ("2>", ["błęd", "bled", "stderr"]),
                       ("2>&1", ["stderr", "stdout", "połącz", "polacz", "łączy", "laczy"]),
                       ("$?", ["kod wyjścia", "kod wyjscia", "exit", "status", "poprzedni"])]),
         expect="> nadpisuje plik; >> dopisuje na końcu; 2> przekierowuje stderr; 2>&1 kieruje stderr tam, gdzie "
                "stdout; $? to kod wyjścia ostatniego polecenia.")
]


def fill() -> None:
    register(_T)
