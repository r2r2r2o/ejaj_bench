# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=c-struct-srednia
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
"""c-struct-srednia — C: struktura i średnia

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="c-struct-srednia", domain="c", kind="c", level=3,
             title="C: struktura i średnia",
             prompt=("Zdefiniuj `struct Punkt { double x, y; }`. Policz średnią współrzędną x "
                     "z trzech punktów (1,2), (3,4), (5,6) i wypisz z dwoma miejscami po kropce: "
                     "`Srednia x: 3.00`. Zwróć kod w ```c."),
             expected_stdout=["Srednia x: 3.00"],
             max_tokens=450,
             solution='''#include <stdio.h>

    struct Punkt { double x, y; };

    int main(void) {
        struct Punkt p[3] = {{1, 2}, {3, 4}, {5, 6}};
        double s = 0;
        for (int i = 0; i < 3; i++) s += p[i].x;
        printf("Srednia x: %.2f\\n", s / 3.0);
        return 0;
    }''',
             expect='#include <stdio.h>\n\n    struct Punkt { double x, y; };\n\n    int main(void) {\n        struct Punkt p[3] = {{1, 2}, {3, 4}, {5, 6}};\n        double s = 0;\n        for (int i = 0; i < 3; i++) s += p[i].x;\n        printf("Srednia x: %.2f\\n", s / 3.0);\n        return 0;\n    }',)
]


def fill() -> None:
    register(_T)
