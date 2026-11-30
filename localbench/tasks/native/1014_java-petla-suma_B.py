# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=java-petla-suma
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
"""java-petla-suma — Java: pętla i suma

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="java-petla-suma", domain="java", kind="java", level=1,
             title="Java: pętla i suma",
             prompt=("Napisz klasę `Main`, która policzy sumę liczb od 1 do 100 i wypisze "
                     "`Suma: 5050`. Zwróć kod w ```java."),
             expected_stdout=["Suma: 5050"],
             max_tokens=350,
             solution='''public class Main {
        public static void main(String[] args) {
            int s = 0;
            for (int i = 1; i <= 100; i++) s += i;
            System.out.println("Suma: " + s);
        }
    }''',
             expect="""public class Main {
        public static void main(String[] args) {
            int s = 0;
            for (int i = 1; i <= 100; i++) s += i;
            System.out.println("Suma: " + s);
        }
    }""",)
]


def fill() -> None:
    register(_T)
