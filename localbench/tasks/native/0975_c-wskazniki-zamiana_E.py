# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=c-wskazniki-zamiana
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""c-wskazniki-zamiana — C: zamiana przez wskaźniki

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="c-wskazniki-zamiana", domain="c", kind="c", level=2,
             title="C: zamiana przez wskaźniki",
             prompt=("Napisz program w C z funkcją `void zamiana(int *a, int *b)`, która zamienia "
                     "wartości. Wypisz wynik dla a=3, b=7 w formacie `a=7 b=3`. Zwróć kod w ```c."),
             expected_stdout=["a=7 b=3"],
             max_tokens=400,
             solution='''#include <stdio.h>

    void zamiana(int *a, int *b) {
        int t = *a;
        *a = *b;
        *b = t;
    }

    int main(void) {
        int a = 3, b = 7;
        zamiana(&a, &b);
        printf("a=%d b=%d\\n", a, b);
        return 0;
    }''',
             expect='#include <stdio.h>\n\n    void zamiana(int *a, int *b) {\n        int t = *a;\n        *a = *b;\n        *b = t;\n    }\n\n    int main(void) {\n        int a = 3, b = 7;\n        zamiana(&a, &b);\n        printf("a=%d b=%d\\n", a, b);\n        return 0;\n    }',)
]


def fill() -> None:
    register(_T)
