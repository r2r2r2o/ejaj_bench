"""test_0580_sandbox_blocks_path_traversal — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.mini_repos import SLUGIFY
from localbench.mini_swe import Sandbox
import os
import pytest
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_sandbox_blocks_path_traversal():
    sb = Sandbox(SLUGIFY)
    try:
        with pytest.raises(ValueError):
            sb.read_file("../../etc/passwd")
        with pytest.raises(ValueError):
            sb.write_file("../evil.py", "x")
    finally:
        sb.cleanup()

