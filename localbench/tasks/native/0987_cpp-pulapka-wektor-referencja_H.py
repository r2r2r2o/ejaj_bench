# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cpp-pulapka-wektor-referencja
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
"""cpp-pulapka-wektor-referencja — Pułapka C++: przekazywanie przez wartość vs referencję

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="cpp-pulapka-wektor-referencja", domain="cpp", kind="cpp", level=4, tags=["edge"],
             title="Pułapka C++: przekazywanie przez wartość vs referencję",
             prompt=("Napisz program w C++ z dwiema funkcjami: `void przezWartosc(std::vector<int> v)` "
                     "i `void przezReferencje(std::vector<int> &v)`, obie dodają 99. Wywołaj obie na "
                     "wektorze {1} i wypisz rozmiary: `po wartosci: 1` oraz `po referencji: 2`."
                     " Zwróć kod w ```cpp."),
             expected_stdout=["po wartosci: 1", "po referencji: 2"],
             max_tokens=500,
             # F0527: obie funkcje z referencją, nie literały.
             require_all_in_code=["przezWartosc", "przezReferencje", "&"],
             forbid_in_code=["po wartosci: 1", "po referencji: 2"],
             solution='''#include <iostream>
    #include <vector>

    void przezWartosc(std::vector<int> v) { v.push_back(99); }
    void przezReferencje(std::vector<int> &v) { v.push_back(99); }

    int main() {
        std::vector<int> v{1};
        przezWartosc(v);
        std::cout << "po wartosci: " << v.size() << std::endl;\\\n        przezReferencje(v);\\\n        std::cout << "po referencji: " << v.size() << std::endl;
        return 0;
    }''',
             expect='#include <iostream>\n    #include <vector>\n\n    void przezWartosc(std::vector<int> v) { v.push_back(99); }\n    void przezReferencje(std::vector<int> &v) { v.push_back(99); }\n\n    int main() {\n        std::vector<int> v{1};\n        przezWartosc(v);\n        std::cout << "po wartosci: " << v.size() << std::endl;\\\n        przezReferencje(v);\\\n        std::cout << "po referencji: " << v.size() << std::endl;\n        return 0;\n    }',)
]


def fill() -> None:
    register(_T)
