# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=c-napisy-dlugosc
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
"""c-napisy-dlugosc — C: długość napisu bez strlen

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="c-napisy-dlugosc", domain="c", kind="c", level=2,
             title="C: długość napisu bez strlen",
             prompt=("Napisz program w C, który policzy długość napisu `\"localbench\"` **bez użycia "
                     "`strlen`** i wypisze `Dlugosc: 10`. Zwróć kod w ```c."),
             expected_stdout=["Dlugosc: 10"],
             forbid_in_code=["strlen"],
             max_tokens=400,
             solution='''#include <stdio.h>

    int main(void) {
        const char *s = "localbench";\\\n        int n = 0;\\\n        while (s[n] != '\\0') n++;\\\n        printf("Dlugosc: %d\\n", n);
        return 0;
    }''',
             expect='#include <stdio.h>\n\n    int main(void) {\n        const char *s = "localbench";\\\n        int n = 0;\\\n        while (s[n] != \'\\0\') n++;\\\n        printf("Dlugosc: %d\\n", n);\n        return 0;\n    }',)
]


def fill() -> None:
    register(_T)
