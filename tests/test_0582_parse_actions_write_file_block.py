"""test_0582_parse_actions_write_file_block — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
from localbench.mini_swe import parse_actions
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_parse_actions_write_file_block():
    text = (
        "Poprawiam plik.\n"
        '```write_file path="shopkit/text.py"\n'
        "import re\n"
        "def slugify(t):\n"
        "    return t\n"
        "```\n"
    )
    actions = parse_actions(text)
    assert actions[0]["action"] == "write_file"
    assert actions[0]["path"] == "shopkit/text.py"
    assert "def slugify" in actions[0]["content"]

