# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=java-wyjatek-try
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
"""java-wyjatek-try — Java: wyjątki i finally

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="java-wyjatek-try", domain="java", kind="java", level=3,
             title="Java: wyjątki i finally",
             prompt=("Napisz klasę `Main`, która w bloku `try` dzieli 10 przez 0, przechwytuje "
                     "`ArithmeticException` i wypisze `Przechwycono`, a w `finally` wypisze `Koniec`."
                     " Zwróć kod w ```java."),
             expected_stdout=["Przechwycono", "Koniec"],
             max_tokens=400,
             solution='''public class Main {
        public static void main(String[] args) {
            try {
                int x = 10 / 0;
                System.out.println(x);
            } catch (ArithmeticException e) {
                System.out.println("Przechwycono");
            } finally {
                System.out.println("Koniec");
            }
        }
    }''',
             expect="""public class Main {
        public static void main(String[] args) {
            try {
                int x = 10 / 0;
                System.out.println(x);
            } catch (ArithmeticException e) {
                System.out.println("Przechwycono");
            } finally {
                System.out.println("Koniec");
            }
        }
    }""",)
]


def fill() -> None:
    register(_T)
