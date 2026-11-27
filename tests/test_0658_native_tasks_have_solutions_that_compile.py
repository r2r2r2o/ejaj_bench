"""test_0658_native_tasks_have_solutions_that_compile — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.util import extract_code
from localbench.tasks import get_tasks
import os
import pytest
import sys
pytestmark = [pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_native_tasks_have_solutions_that_compile():
    """Każde zadanie C/C++/Java: wzorzec musi się skompilować i dać oczekiwane wyjście."""
    from localbench.native import check_stdout, run_native, toolchain_status
    from localbench.tasks import get_tasks
    from localbench.util import extract_code

    st = toolchain_status()
    if not (st["c"]["ok"] and st["cpp"]["ok"] and st["java"]["ok"]):
        pytest.skip("brak pełnego toolchainu")
    broken = []
    for dom in ("c", "cpp", "java"):
        for t in get_tasks(domains=[dom]):
            # dziedzina `java` ma też zadania koncepcyjne (kind="text") — te nie mają
            # wzorca do kompilacji, więc nie należą do tego testu
            if t.kind not in ("c", "cpp", "java"):
                continue
            # wzorce z hard_top.py są już w blokach ``` — do kompilatora idzie sam kod
            kod = extract_code(t.solution, (t.kind, "")) or t.solution
            ok, det = check_stdout(run_native(t.kind, kod), t.expected_stdout or [])
            if not ok:
                broken.append((t.key, det[:120]))
    assert not broken, broken

