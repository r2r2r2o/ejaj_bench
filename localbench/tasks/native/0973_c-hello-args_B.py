# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=c-hello-args
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""c-hello-args — C: argumenty i wypisanie (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="c-hello-args", domain="c", kind="c", level=1,
             title="C: argumenty i wypisanie (banalne)",
             prompt=("Napisz program w C, który wypisze dokładnie dwie linie:\n"
                     "`Hello, C!` oraz `Liczba argumentów: 1`.\n"
                     "Użyj `printf`. Zwróć kod w ```c."),
             expected_stdout=["Hello, C!", "Liczba argumentów: 1"],
             max_tokens=350,
             solution='''#include <stdio.h>

    int main(int argc, char **argv) {
        (void)argv;
        printf("Hello, C!\\n");
        printf("Liczba argumentów: %d\\n", argc);
        return 0;
    }''',
             expect='#include <stdio.h>\n\n    int main(int argc, char **argv) {\n        (void)argv;\n        printf("Hello, C!\\n");\n        printf("Liczba argumentów: %d\\n", argc);\n        return 0;\n    }',)
]


def fill() -> None:
    register(_T)
