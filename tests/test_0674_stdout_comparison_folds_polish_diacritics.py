"""test_0674_stdout_comparison_folds_polish_diacritics — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_stdout_comparison_folds_polish_diacritics():
    """Polski znak nie może decydować o punkcie za zadanie z kodu C/C++.

    `cpp-hello-str` każe wypisać `C++ dziala`, a model wypisał poprawne `C++ działa`
    i tracił punkt — kara za polszczyznę, nie za błąd. Składamy obie strony do ASCII,
    przy okazji naprawiając śmieci z konsoli Windows (CP1250: „dzia³a”).
    """
    from localbench.util import line_matches

    assert line_matches("C++ działa", "C++ dziala")
    assert line_matches("C++ dziala", "C++ dziala")
    assert line_matches("dzia³a", "działa")              # CP1250 odczytane jako latin-1
    assert line_matches("Liczba argumentów: 1", "Liczba argumentow: 1")
    assert not line_matches("Java dziala", "C++ dziala")   # treść nadal musi się zgadzać
    assert not line_matches("3=7", "a=7 b=3")

    # pełna ścieżka: zadanie C++ zalicza odpowiedź z ogonkiem
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    T = {t.key: t for t in get_tasks()}
    kod = '```cpp\n#include <iostream>\n#include <string>\nint main() { std::string s = "C++ działa";' \
          ' std::cout << s << std::endl; return 0; }\n```'
    assert _evaluate(T["cpp-hello-str"], kod)[0] == 1.0

