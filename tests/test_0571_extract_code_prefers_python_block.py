"""test_0571_extract_code_prefers_python_block — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.util import extract_code
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_extract_code_prefers_python_block():
    text = "Opis\n```python\ndef f():\n    return 1\n```\n"
    assert "def f()" in extract_code(text)

