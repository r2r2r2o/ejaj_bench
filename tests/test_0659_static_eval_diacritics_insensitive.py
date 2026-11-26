"""test_0659_static_eval_diacritics_insensitive — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_static_eval_diacritics_insensitive():
    """Odpowiedź „z innego wątku” i wzorzec „innego watku” muszą się dopasować —
    inaczej karzemy model za poprawną polszczyznę."""
    from localbench.static_eval import must_have

    # grupa = synonimy JEDNEGO wymagania; „watek” i „watku” to warianty tej samej formy
    ev = must_have([["watek", "watku", "thread"], ["invoke"]])
    assert ev("Aktualizacja z innego wątku przez Invoke")[0] == 1.0
    assert ev("Aktualizacja z innego watku przez Invoke")[0] == 1.0

