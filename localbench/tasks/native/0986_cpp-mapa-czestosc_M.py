# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cpp-mapa-czestosc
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
"""cpp-mapa-czestosc — C++: std::map — częstości

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="cpp-mapa-czestosc", domain="cpp", kind="cpp", level=3,
             title="C++: std::map — częstości",
             prompt=("Policz częstości znaków w napisie `\"aba\"` używając `std::map<char,int>` "
                     "i wypisz: `a=2` oraz `b=1` (rosnąco po znaku). Zwróć kod w ```cpp."),
             expected_stdout=["a=2", "b=1"],
             max_tokens=400,
             # F0527: liczyć mapą, nie wypisywać literałów.
             require_all_in_code=["std::map"],
             forbid_in_code=['"a=2"', '"b=1"'],
             solution='''#include <iostream>
    #include <map>
    #include <string>

    int main() {
        std::string s = "aba";\\\n        std::map<char, int> m;\\\n        for (char c : s) m[c]++;\\\n        for (const auto &kv : m) std::cout << kv.first << "=" << kv.second << std::endl;
        return 0;
    }''',
             expect='#include <iostream>\n    #include <map>\n    #include <string>\n\n    int main() {\n        std::string s = "aba";\\\n        std::map<char, int> m;\\\n        for (char c : s) m[c]++;\\\n        for (const auto &kv : m) std::cout << kv.first << "=" << kv.second << std::endl;\n        return 0;\n    }',)
]


def fill() -> None:
    register(_T)
