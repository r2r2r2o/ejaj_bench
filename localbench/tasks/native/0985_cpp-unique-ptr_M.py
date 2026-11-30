# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cpp-unique-ptr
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
"""cpp-unique-ptr — C++: unique_ptr (RAII)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="cpp-unique-ptr", domain="cpp", kind="cpp", level=3,
             title="C++: unique_ptr (RAII)",
             prompt=("Napisz program w C++, który utworzy `std::unique_ptr<int>` z wartością 42 "
                     "przez `std::make_unique`, wypisze `Wartosc: 42`, a następnie **przeniesie** "
                     "własność przez `std::move` do drugiego wskaźnika i wypisze `Po move: 42`."
                     " Zwróć kod w ```cpp."),
             expected_stdout=["Wartosc: 42", "Po move: 42"],
             max_tokens=450,
             # F0527: make_unique + move, nie literały.
             require_all_in_code=["make_unique", "std::move"],
             forbid_in_code=["Wartosc: 42", "Po move: 42"],
             solution='''#include <iostream>
    #include <memory>

    int main() {
        auto a = std::make_unique<int>(42);
        std::cout << "Wartosc: " << *a << std::endl;\\\n        std::unique_ptr<int> b = std::move(a);\\\n        std::cout << "Po move: " << *b << std::endl;
        return 0;
    }''',
             expect='#include <iostream>\n    #include <memory>\n\n    int main() {\n        auto a = std::make_unique<int>(42);\n        std::cout << "Wartosc: " << *a << std::endl;\\\n        std::unique_ptr<int> b = std::move(a);\\\n        std::cout << "Po move: " << *b << std::endl;\n        return 0;\n    }',)
]


def fill() -> None:
    register(_T)
