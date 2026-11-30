# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cpp-hello-str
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
"""cpp-hello-str — C++: string i wypisanie (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="cpp-hello-str", domain="cpp", kind="cpp", level=1,
             title="C++: string i wypisanie (banalne)",
             prompt=("Napisz program w C++, który wypisze `C++ dziala` używając `std::cout` "
                     "i `std::string`. Zwróć kod w ```cpp."),
             expected_stdout=["C++ dziala"],
             max_tokens=300,
             # F0527: sam stdout nie wystarcza — wymagane konstrukty z promptu.
             require_all_in_code=["std::string", "std::cout"],
             forbid_in_code=["printf", "puts("],
             solution='''#include <iostream>
    #include <string>

    int main() {
        std::string s = "C++ dziala";
        std::cout << s << std::endl;
        return 0;
    }''',
             expect="""#include <iostream>
    #include <string>

    int main() {
        std::string s = "C++ dziala";
        std::cout << s << std::endl;
        return 0;
    }""",)
]


def fill() -> None:
    register(_T)
