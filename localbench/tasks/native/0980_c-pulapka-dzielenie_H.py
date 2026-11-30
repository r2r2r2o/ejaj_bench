# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=c-pulapka-dzielenie
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""c-pulapka-dzielenie — Pułapka C: dzielenie całkowite

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="c-pulapka-dzielenie", domain="c", kind="c", level=4, tags=["edge"],
             title="Pułapka C: dzielenie całkowite",
             prompt=("W C `7 / 2` to 3, a `7 % 2` to 1. Napisz program, który wypisze oba wyniki "
                     "w formacie `7/2=3 7%2=1` oraz **poprawny** wynik zmiennoprzecinkowy "
                     "w drugiej linii jako `7.0/2=3.50`. Użyj rzutowania. Zwróć kod w ```c."),
             expected_stdout=["7/2=3 7%2=1", "7.0/2=3.50"],
             max_tokens=450,
             # F0421: prompt wymaga rzutowania — wzorzec używa jawnego castu,
             # a grader wymaga go składniowo (sam poprawny stdout nie wystarcza).
             require_in_code=["(double)", "(float)"],
             solution='''#include <stdio.h>

    int main(void) {
        printf("7/2=%d 7%%2=%d\\n", 7 / 2, 7 % 2);\\\n        printf("7.0/2=%.2f\\n", (double)7 / 2);
        return 0;
    }''',
             expect='#include <stdio.h>\n\n    int main(void) {\n        printf("7/2=%d 7%%2=%d\\n", 7 / 2, 7 % 2);\\\n        printf("7.0/2=%.2f\\n", (double)7 / 2);\n        return 0;\n    }',)
]


def fill() -> None:
    register(_T)
