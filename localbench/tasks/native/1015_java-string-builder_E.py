# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=java-string-builder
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
"""java-string-builder — Java: StringBuilder

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="java-string-builder", domain="java", kind="java", level=2,
             title="Java: StringBuilder",
             prompt=("Napisz klasę `Main`, która zbuduje napis z liter 'a','b','c' używając "
                     "`StringBuilder` i wypisze `abc` oraz jego długość jako `dlugosc: 3`."
                     " Zwróć kod w ```java."),
             expected_stdout=["abc", "dlugosc: 3"],
             max_tokens=400,
             solution='''public class Main {
        public static void main(String[] args) {
            StringBuilder sb = new StringBuilder();
            sb.append('a').append('b').append('c');
            System.out.println(sb.toString());
            System.out.println("dlugosc: " + sb.length());
        }
    }''',
             expect="""public class Main {
        public static void main(String[] args) {
            StringBuilder sb = new StringBuilder();
            sb.append('a').append('b').append('c');
            System.out.println(sb.toString());
            System.out.println("dlugosc: " + sb.length());
        }
    }""",)
]


def fill() -> None:
    register(_T)
