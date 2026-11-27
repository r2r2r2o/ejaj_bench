"""test_0657_native_forbidden_construct_scores_zero — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys
import pytest
pytestmark = [pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_native_forbidden_construct_scores_zero():
    """Zadanie „bez strlen” musi odrzucić rozwiązanie używające strlen."""
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    t = get_tasks(keys=["c-napisy-dlugosc"])[0]
    with_strlen = ('```c\n#include <stdio.h>\n#include <string.h>\n'
                   'int main(void){printf("Dlugosc: %zu\\n", strlen("localbench"));return 0;}\n```')
    without = ('```c\n#include <stdio.h>\nint main(void){int n=0;const char*s="localbench";'
               'while(s[n])n++;printf("Dlugosc: %d\\n",n);return 0;}\n```')
    assert _evaluate(t, with_strlen)[0] == 0.0
    assert _evaluate(t, without)[0] == 1.0

