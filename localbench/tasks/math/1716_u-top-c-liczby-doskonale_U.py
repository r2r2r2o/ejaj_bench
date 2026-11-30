# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=u-top-c-liczby-doskonale
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""u-top-c-liczby-doskonale — C: liczby doskonałe do 10 000

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="u-top-c-liczby-doskonale", domain="c", level=6,
             title="C: liczby doskonałe do 10 000",
             prompt=(
                 "Napisz w C program, który wypisze liczby doskonałe mniejsze od 10 000 "
                 "(liczba równa sumie swoich dzielników właściwych), każda w osobnej linii. "
                 "Odpowiedz w bloku ```c```."
             ),
             max_tokens=800,
             kind="c",
             expected_stdout=["6", "28", "496", "8128"],
             tags=["code"],
             expect='```c\n#include <stdio.h>\nint main(void) {\n    for (int n = 2; n < 10000; n++) {\n        int s = 1;\n        for (int d = 2; d * d <= n; d++)\n            if (n % d == 0) { s += d; if (d != n / d) s += n / d; }\n        if (s == n) printf("%d\\n", n);\n    }\n    return 0;\n}\n```',
             solution='''```c
#include <stdio.h>
int main(void) {
    for (int n = 2; n < 10000; n++) {
        int s = 1;
        for (int d = 2; d * d <= n; d++)
            if (n % d == 0) { s += d; if (d != n / d) s += n / d; }
        if (s == n) printf("%d\\n", n);
    }
    return 0;
}
```''')
]


def fill() -> None:
    _JEZYK = {"code": "python", "c": "c", "cpp": "cpp", "sql": "sql"}
    for _t in _T:
        if _t.solution and "```" not in _t.solution:
            _jez = _JEZYK.get(_t.kind)
            if _jez:
                _t.solution = f"```{_jez}\n{_t.solution}\n```"
    register(_T)
