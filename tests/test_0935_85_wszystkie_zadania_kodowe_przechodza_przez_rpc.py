"""test_0935_85_wszystkie_zadania_kodowe_przechodza_przez_rpc — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.util import extract_code
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_85_wszystkie_zadania_kodowe_przechodza_przez_rpc():
    """#85: 66 zadań z `test_code` muszą dostać 1.0 po zmianie mechanizmu.

    Protokół obsługuje: globals(), stanowe obiekty (LRU/TTL), własne wyjątki,
    DataFrame przez bezpieczny JSON, `open()` plików danych, dekoratory,
    nieskończone generatory i zadanie meta czytające `__file__`.
    """
    from localbench.tasks import get_tasks
    from localbench.sandbox import run_python_sandboxed
    from localbench.util import extract_code

    zadania = [t for t in get_tasks() if getattr(t, "test_code", None)]
    assert len(zadania) == 66, f"zmieniła się liczba zadań kodowych: {len(zadania)}"
    zle = []
    for t in zadania:
        # Wzorce mogą zawierać ogrodzenia Markdown, tak jak odpowiedź modelu.
        r = run_python_sandboxed(extract_code(t.solution or ""), t.test_code, t.data_files,
                                 timeout_s=25)
        if not r["passed"] or r.get("grader") != "rpc":
            zle.append((t.key, r["output"][:150]))
    assert not zle, f"referencje nie przeszły przez RPC: {zle}"

