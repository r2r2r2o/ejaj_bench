# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cpp-sort-lambda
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
"""cpp-sort-lambda — C++: sortowanie z lambdą

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="cpp-sort-lambda", domain="cpp", kind="cpp", level=3,
             title="C++: sortowanie z lambdą",
             prompt=("Napisz program w C++, który posortuje `std::vector<int>{5,2,8,1,9}` **malejąco** "
                     "używając `std::sort` z lambdą i wypisze `9 8 5 2 1`. Zwróć kod w ```cpp."),
             expected_stdout=["9 8 5 2 1"],
             max_tokens=700,
             # F0527: std::sort z lambdą, nie literał.
             require_all_in_code=["std::sort", "[]"],
             forbid_in_code=["9 8 5 2 1"],
             solution='''#include <algorithm>
    #include <iostream>
    #include <vector>

    int main() {
        std::vector<int> v{5, 2, 8, 1, 9};
        std::sort(v.begin(), v.end(), [](int a, int b) { return a > b; });
        for (size_t i = 0; i < v.size(); i++)
            std::cout << v[i] << (i + 1 == v.size() ? "\\n" : " ");
        return 0;
    }''',
             expect='#include <algorithm>\n    #include <iostream>\n    #include <vector>\n\n    int main() {\n        std::vector<int> v{5, 2, 8, 1, 9};\n        std::sort(v.begin(), v.end(), [](int a, int b) { return a > b; });\n        for (size_t i = 0; i < v.size(); i++)\n            std::cout << v[i] << (i + 1 == v.size() ? "\\n" : " ");\n        return 0;\n    }',)
]


def fill() -> None:
    register(_T)
