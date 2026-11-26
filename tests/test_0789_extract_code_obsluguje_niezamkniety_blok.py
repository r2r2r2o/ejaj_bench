"""test_0789_extract_code_obsluguje_niezamkniety_blok — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.util import extract_code
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_extract_code_obsluguje_niezamkniety_blok():
    """Odpowiedź ucięta limitem ma blok bez zamykającego ``` — musi się wyciąć.

    Regresja z przebiegu 20261111-214702 (`kod-lru`): model zużył limit
    `max_tokens` w połowie `put()`, więc blok nigdy się nie zamknął. Wtedy
    `extract_code` zwracał CAŁY tekst razem z „```python” w pierwszej linii,
    a sandbox wywalał się na `SyntaxError: invalid syntax` — zadanie dostało 0
    nie za zły kod, tylko za brak domknięcia ogrodzenia.
    """
    from localbench.util import extract_code

    uciete = "```python\nclass X:\n    def f(self):\n        return 1"
    kod = extract_code(uciete)
    assert kod.startswith("class X:"), f"zostało ogrodzenie: {kod[:40]!r}"
    assert "```" not in kod
    import ast as _ast
    _ast.parse(kod)          # kod jest niepełny, ale składniowo poprawny do końca

    # zamknięty blok działa jak wcześniej
    assert extract_code("```python\nx = 1\n```").strip() == "x = 1"
    # blok innego języka niż Python nie może zostać wzięty jako Python
    assert extract_code("```sql\nSELECT 1\n```").strip() == "SELECT 1"

