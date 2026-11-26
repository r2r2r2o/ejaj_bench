"""test_0581_sandbox_run_rejects_shell_escape — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.mini_repos import SLUGIFY
from localbench.mini_swe import Sandbox
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_sandbox_run_rejects_shell_escape():
    sb = Sandbox(SLUGIFY)
    try:
        out = sb.run("bash -c 'echo hi'")
        assert "niedozwolone" in out
    finally:
        sb.cleanup()

