"""test_0583_parse_actions_json_tool_call — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
from localbench.mini_swe import parse_actions
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_parse_actions_json_tool_call():
    text = '```action\n{"action": "read_file", "path": "shopkit/text.py"}\n```'
    actions = parse_actions(text)
    assert actions == [{"action": "read_file", "path": "shopkit/text.py"}]

