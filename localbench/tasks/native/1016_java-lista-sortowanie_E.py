# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=java-lista-sortowanie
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
"""java-lista-sortowanie — Java: ArrayList i sortowanie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="java-lista-sortowanie", domain="java", kind="java", level=2,
             title="Java: ArrayList i sortowanie",
             prompt=("Napisz klasę `Main`, która wstawi do `ArrayList<Integer>` liczby 5,2,8,1, "
                     "posortuje je rosnąco (`Collections.sort` lub `List.sort`) i wypisze "
                     "`1 2 5 8`. Zwróć kod w ```java."),
             expected_stdout=["1 2 5 8"],
             max_tokens=450,
             solution='''import java.util.ArrayList;
    import java.util.Collections;

    public class Main {
        public static void main(String[] args) {
            ArrayList<Integer> l = new ArrayList<>();
            for (int x : new int[]{5, 2, 8, 1}) l.add(x);
            Collections.sort(l);
            StringBuilder sb = new StringBuilder();
            for (int i = 0; i < l.size(); i++) sb.append(i == 0 ? "" : " ").append(l.get(i));
            System.out.println(sb);
        }
    }''',
             expect="""import java.util.ArrayList;
    import java.util.Collections;

    public class Main {
        public static void main(String[] args) {
            ArrayList<Integer> l = new ArrayList<>();
            for (int x : new int[]{5, 2, 8, 1}) l.add(x);
            Collections.sort(l);
            StringBuilder sb = new StringBuilder();
            for (int i = 0; i < l.size(); i++) sb.append(i == 0 ? "" : " ").append(l.get(i));
            System.out.println(sb);
        }
    }""",)
]


def fill() -> None:
    register(_T)
