# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=java-pulapka-equals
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
"""java-pulapka-equals — Pułapka Java: == vs equals

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="java-pulapka-equals", domain="java", kind="java", level=4, tags=["edge"],
             title="Pułapka Java: == vs equals",
             prompt=("Napisz klasę `Main`, która zbuduje dwa napisy `\"abc\"` przez `new String(...)` "
                     "i wypisze wynik porównania `==` jako `==: false`, a `equals` jako `equals: true`."
                     " Zwróć kod w ```java."),
             expected_stdout=["==: false", "equals: true"],
             max_tokens=450,
             solution='''public class Main {
        public static void main(String[] args) {
            String a = new String("abc");
            String b = new String("abc");
            System.out.println("==: " + (a == b));
            System.out.println("equals: " + a.equals(b));
        }
    }''',
             expect="""public class Main {
        public static void main(String[] args) {
            String a = new String("abc");
            String b = new String("abc");
            System.out.println("==: " + (a == b));
            System.out.println("equals: " + a.equals(b));
        }
    }""",)
]


def fill() -> None:
    register(_T)
