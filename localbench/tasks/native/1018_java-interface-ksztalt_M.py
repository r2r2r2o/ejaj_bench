# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=java-interface-ksztalt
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
"""java-interface-ksztalt — Java: interfejs i implementacja

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="java-interface-ksztalt", domain="java", kind="java", level=3,
             title="Java: interfejs i implementacja",
             prompt=("Zdefiniuj interfejs `Ksztalt` z metodą `double pole()`. Zaimplementuj go w klasie "
                     "`Kwadrat` (bok 4). Wypisz `Pole: 16.0`. Wszystko w jednym pliku (klasa publiczna "
                     "`Main`). Zwróć kod w ```java."),
             expected_stdout=["Pole: 16.0"],
             max_tokens=500,
             solution='''interface Ksztalt {
        double pole();
    }

    class Kwadrat implements Ksztalt {
        private final double bok;
        Kwadrat(double bok) { this.bok = bok; }
        public double pole() { return bok * bok; }
    }

    public class Main {
        public static void main(String[] args) {
            Ksztalt k = new Kwadrat(4);
            System.out.println("Pole: " + k.pole());
        }
    }''',
             expect="""interface Ksztalt {
        double pole();
    }

    class Kwadrat implements Ksztalt {
        private final double bok;
        Kwadrat(double bok) { this.bok = bok; }
        public double pole() { return bok * bok; }
    }

    public class Main {
        public static void main(String[] args) {
            Ksztalt k = new Kwadrat(4);
            System.out.println("Pole: " + k.pole());
        }
    }""",)
]


def fill() -> None:
    register(_T)
