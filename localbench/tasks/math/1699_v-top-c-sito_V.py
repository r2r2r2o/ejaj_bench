# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=v-top-c-sito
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
"""v-top-c-sito — C: sito Eratostenesa do 100

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="v-top-c-sito", domain="c", level=5,
             title="C: sito Eratostenesa do 100",
             prompt=(
                 "Napisz w C program, który wypisze LICZBĘ liczb pierwszych w zakresie 1..100 "
                 "(sitem Eratostenesa) oraz ostatnią z nich, w formacie:\n"
                 "`Liczb: <n>`\n`Ostatnia: <p>`\n"
                 "Odpowiedz w bloku ```c```."
             ),
             max_tokens=700,
             kind="c",
             expected_stdout=["Liczb: 25", "Ostatnia: 97"],
             tags=["code"],
             expect='```c\n#include <stdio.h>\nint main(void) {\n    int sito[101] = {0};\n    for (int i = 2; i * i <= 100; i++)\n        if (!sito[i])\n            for (int j = i * i; j <= 100; j += i) sito[j] = 1;\n    int n = 0, ost = 0;\n    for (int i = 2; i <= 100; i++) if (!sito[i]) { n++; ost = i; }\n    printf("Liczb: %d\\nOstatnia: %d\\n", n, ost);\n    return 0;\n}\n```',
             solution='''```c
#include <stdio.h>
int main(void) {
    int sito[101] = {0};
    for (int i = 2; i * i <= 100; i++)
        if (!sito[i])
            for (int j = i * i; j <= 100; j += i) sito[j] = 1;
    int n = 0, ost = 0;
    for (int i = 2; i <= 100; i++) if (!sito[i]) { n++; ost = i; }
    printf("Liczb: %d\\nOstatnia: %d\\n", n, ost);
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
