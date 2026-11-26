"""test_0569_first_json_from_fenced_block — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.util import first_json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_first_json_from_fenced_block():
    text = 'Oto wynik:\n```json\n{"pierwiastek": "żelazo", "symbol": "Fe"}\n```'
    data = first_json(text)
    assert data == {"pierwiastek": "żelazo", "symbol": "Fe"}

