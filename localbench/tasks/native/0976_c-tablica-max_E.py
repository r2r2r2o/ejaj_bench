# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=c-tablica-max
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
"""c-tablica-max — C: maksimum w tablicy

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="c-tablica-max", domain="c", kind="c", level=2,
             title="C: maksimum w tablicy",
             prompt=("Napisz program w C, który znajdzie maksimum tablicy `{4, -2, 9, 9, 1, 0}` "
                     "i wypisze `Maks: 9`. Zwróć kod w ```c."),
             expected_stdout=["Maks: 9"],
             max_tokens=400,
             solution='''#include <stdio.h>

    int main(void) {
        int t[] = {4, -2, 9, 9, 1, 0};
        int n = (int)(sizeof(t) / sizeof(t[0]));
        int m = t[0];
        for (int i = 1; i < n; i++) if (t[i] > m) m = t[i];
        printf("Maks: %d\\n", m);
        return 0;
    }''',
             expect='#include <stdio.h>\n\n    int main(void) {\n        int t[] = {4, -2, 9, 9, 1, 0};\n        int n = (int)(sizeof(t) / sizeof(t[0]));\n        int m = t[0];\n        for (int i = 1; i < n; i++) if (t[i] > m) m = t[i];\n        printf("Maks: %d\\n", m);\n        return 0;\n    }',)
]


def fill() -> None:
    register(_T)
