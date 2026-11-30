# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cpp-vector-suma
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
"""cpp-vector-suma — C++: vector i suma

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="cpp-vector-suma", domain="cpp", kind="cpp", level=2,
             title="C++: vector i suma",
             prompt=("Napisz program w C++, który wypełni `std::vector<int>` liczbami 1..5, policzy "
                     "sumę (range-based for) i wypisze `Suma: 15`. Zwróć kod w ```cpp."),
             expected_stdout=["Suma: 15"],
             max_tokens=350,
             # F0527: liczyć (vector + pętla), nie wypisywać literał.
             require_all_in_code=["std::vector", "for"],
             forbid_in_code=["Suma: 15"],
             solution='''#include <iostream>
    #include <vector>

    int main() {
        std::vector<int> v{1, 2, 3, 4, 5};
        int s = 0;
        for (int x : v) s += x;
        std::cout << "Suma: " << s << std::endl;
        return 0;
    }''',
             expect="""#include <iostream>
    #include <vector>

    int main() {
        std::vector<int> v{1, 2, 3, 4, 5};
        int s = 0;
        for (int x : v) s += x;
        std::cout << "Suma: " << s << std::endl;
        return 0;
    }""",)
]


def fill() -> None:
    register(_T)
