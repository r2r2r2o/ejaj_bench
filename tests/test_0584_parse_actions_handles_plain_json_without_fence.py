"""test_0584_parse_actions_handles_plain_json_without_fence — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
from localbench.mini_swe import parse_actions
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_parse_actions_handles_plain_json_without_fence():
    assert parse_actions('{"action": "list_files"}')[0]["action"] == "list_files"

