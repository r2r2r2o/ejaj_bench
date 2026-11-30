# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=java-hello-main
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""java-hello-main — Java: metoda main (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="java-hello-main", domain="java", kind="java", level=1,
             title="Java: metoda main (banalne)",
             prompt=("Napisz klasę `Main` z metodą `public static void main(String[] args)`, która "
                     "wypisze `Java dziala`. Zwróć kod w ```java."),
             expected_stdout=["Java dziala"],
             max_tokens=300,
             solution='''public class Main {
        public static void main(String[] args) {
            System.out.println("Java dziala");
        }
    }''',
             expect="""public class Main {
        public static void main(String[] args) {
            System.out.println("Java dziala");
        }
    }""",)
]


def fill() -> None:
    register(_T)
