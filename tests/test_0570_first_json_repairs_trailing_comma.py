"""test_0570_first_json_repairs_trailing_comma — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.util import first_json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_first_json_repairs_trailing_comma():
    assert first_json('{"a": 1, "b": 2,}') == {"a": 1, "b": 2}

