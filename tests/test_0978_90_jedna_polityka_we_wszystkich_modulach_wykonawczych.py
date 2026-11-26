"""test_0978_90_jedna_polityka_we_wszystkich_modulach_wykonawczych — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import pathlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _89_korzen():
    import pathlib
    return pathlib.Path(__file__).resolve().parent.parent


def test_90_jedna_polityka_we_wszystkich_modulach_wykonawczych():
    """Ocena: „Native and mini-SWE subprocess paths also need one policy"."""
    root = _89_korzen() / "localbench"
    pliki = {
        "sandbox.py", "rpc_grader.py", "mini_swe.py", "native.py",
        "native_ext.py", "quality.py", "sandbox_check.py",
        "tasks/_internal/ext.py", "tasks/_internal/shard08_review.py",
    }
    for nazwa in pliki:
        tresc = (root / nazwa).read_text(encoding="utf-8")
        if nazwa == "tasks/_internal/shard08_review.py":
            # Ewaluator bash deleguje do run_bash_sandboxed() (tam jest brama),
            # a znacznik requires_exec pozwala odmowic wczesniej w _evaluate.
            assert "requires_exec" in tresc and "run_bash_sandboxed" in tresc
            continue
        assert "require_host_isolation" in tresc or "exec_policy" in tresc \
            or "exec_mode" in tresc, f"{nazwa} omija wspolna polityke"
    # Zadna sciezka nie moze miec wlasnego, miekkego warunku odmowy.
    for nazwa in ("sandbox.py", "quality.py", "rpc_grader.py", "mini_swe.py"):
        tresc = (root / nazwa).read_text(encoding="utf-8")
        # `os.name != "posix"` jest POPRAWNE w _limits_kwargs (brak RLIMIT na
        # Windows). Zabronione jest tylko sklejanie go z brama izolacji (#71).
        assert 'os.name != "posix" and _wymagaj_izolacji' not in tresc, \
            f"{nazwa}: wrocil warunek, ktory wylaczal odmowe na Linuksie"
        assert 'os.name != "posix" and require_host_isolation' not in tresc

