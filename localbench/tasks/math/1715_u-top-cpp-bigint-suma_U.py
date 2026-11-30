# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=u-top-cpp-bigint-suma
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
"""u-top-cpp-bigint-suma — C++: suma cyfr 2^1000 bez bibliotek

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="u-top-cpp-bigint-suma", domain="cpp", level=6,
             title="C++: suma cyfr 2^1000 bez bibliotek",
             prompt=(
                 "Napisz w C++ program, który policzy sumę cyfr 2^1000. Nie możesz używać "
                 "typów zmiennoprzecinkowych ani bibliotek bigint — musisz trzymać cyfry "
                 "w tablicy/make ręczne mnożenie przez 2 tysiąc razy. Wypisz samą sumę. "
                 "Odpowiedz w bloku ```cpp```."
             ),
             max_tokens=800,
             kind="cpp",
             expected_stdout=["1366"],
             tags=["code"],
             # F0527: ręczna arytmetyka (pętla), nie literał ani biblioteka bigint.
             require_in_code=["for", "while"],
             forbid_in_code=["1366", "boost", "cpp_int", "multiprecision"],
             expect="""```cpp
#include <iostream>
#include <vector>
int main() {
    std::vector<int> cyfry{1};
    for (int i = 0; i < 1000; i++) {
        int carry = 0;
        for (auto &d : cyfry) { int v = d * 2 + carry; d = v % 10; carry = v / 10; }
        if (carry) cyfry.push_back(carry);
    }
    int s = 0; for (int d : cyfry) s += d;
    std::cout << s << std::endl;
}
```""",
             solution=(
"#include <iostream>\n#include <vector>\n"
                      "int main() {\n"
                      "    std::vector<int> cyfry{1};\n"
                      "    for (int i = 0; i < 1000; i++) {\n"
                      "        int carry = 0;\n"
                      "        for (auto &d : cyfry) { int v = d * 2 + carry; d = v % 10; carry = v / 10; }\n"
                      "        if (carry) cyfry.push_back(carry);\n"
                      "    }\n"
                      "    int s = 0; for (int d : cyfry) s += d;\n"
                      "    std::cout << s << std::endl;\n"
                      "}"))
]


def fill() -> None:
    _JEZYK = {"code": "python", "c": "c", "cpp": "cpp", "sql": "sql"}
    for _t in _T:
        if _t.solution and "```" not in _t.solution:
            _jez = _JEZYK.get(_t.kind)
            if _jez:
                _t.solution = f"```{_jez}\n{_t.solution}\n```"
    register(_T)
