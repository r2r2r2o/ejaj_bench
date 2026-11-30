# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=c-malloc-tablica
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
"""c-malloc-tablica — C: dynamiczna tablica (malloc/free)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="c-malloc-tablica", domain="c", kind="c", level=3,
             title="C: dynamiczna tablica (malloc/free)",
             prompt=("Napisz program w C, który zaalokuje tablicę 5 intów przez `malloc`, wypełni ją "
                     "kwadratami indeksów (0,1,4,9,16), wypisze `0 1 4 9 16` w jednej linii i zwolni "
                     "pamięć przez `free`. Zwróć kod w ```c."),
             expected_stdout=["0 1 4 9 16"],
             max_tokens=450,
             solution='''#include <stdio.h>
    #include <stdlib.h>

    int main(void) {
        int *t = malloc(5 * sizeof(int));
        if (!t) return 1;
        for (int i = 0; i < 5; i++) t[i] = i * i;
        for (int i = 0; i < 5; i++) printf("%d%s", t[i], i == 4 ? "\\n" : " ");
        free(t);
        return 0;
    }''',
             expect='#include <stdio.h>\n    #include <stdlib.h>\n\n    int main(void) {\n        int *t = malloc(5 * sizeof(int));\n        if (!t) return 1;\n        for (int i = 0; i < 5; i++) t[i] = i * i;\n        for (int i = 0; i < 5; i++) printf("%d%s", t[i], i == 4 ? "\\n" : " ");\n        free(t);\n        return 0;\n    }',)
]


def fill() -> None:
    register(_T)
