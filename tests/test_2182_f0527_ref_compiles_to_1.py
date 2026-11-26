"""test_2182_f0527_ref_compiles_to_1 — wyodrębnione z tests/test_shard10_f0527_cpp_constructs.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

HARDCODED = {
    "cpp-hello-str": "```cpp\n#include <iostream>\nint main() { "
        'std::cout << "C++ dziala" << std::endl; return 0; }\n```',
    "cpp-vector-suma": "```cpp\n#include <iostream>\nint main() { "
        'std::cout << "Suma: 15" << std::endl; return 0; }\n```',
    "cpp-klasa-prostokat": "```cpp\n#include <iostream>\nint main() { "
        'std::cout << "Pole: 20" << std::endl; return 0; }\n```',
    "cpp-sort-lambda": "```cpp\n#include <iostream>\nint main() { "
        'std::cout << "9 8 5 2 1" << std::endl; return 0; }\n```',
    "cpp-unique-ptr": "```cpp\n#include <iostream>\nint main() { "
        'std::cout << "Wartosc: 42" << std::endl; '
        'std::cout << "Po move: 42" << std::endl; return 0; }\n```',
    "cpp-mapa-czestosc": "```cpp\n#include <iostream>\nint main() { "
        'std::cout << "a=2" << std::endl; '
        'std::cout << "b=1" << std::endl; return 0; }\n```',
    "cpp-pulapka-wektor-referencja": "```cpp\n#include <iostream>\nint main() { "
        'std::cout << "po wartosci: 1" << std::endl; '
        'std::cout << "po referencji: 2" << std::endl; return 0; }\n```',
    "u-top-cpp-bigint-suma": "```cpp\n#include <iostream>\nint main() { "
        'std::cout << "1366" << std::endl; return 0; }\n```',
}


def _solution_text(task):
    sol = task.solution or ""
    return sol if sol.strip().startswith("```") else "```cpp\n" + sol + "\n```"


@pytest.mark.parametrize("key", list(HARDCODED))
def test_f0527_ref_compiles_to_1(key):
    task = get_task(key)
    assert _evaluate(task, _solution_text(task))[0] == 1.0

