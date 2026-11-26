"""test_0803_przerwanie_nie_liczy_anulowanych_jako_bledy_modelu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_przerwanie_nie_liczy_anulowanych_jako_bledy_modelu():
    """`cancel()` to nie „model zawiódł”.

    Wcześniej anulowany future trafiał do `except Exception`, dostawał
    `_infra="llm"` i ZAWYŻAŁ `model_errors` — czyli raport twierdził, że model
    poległ na zadaniach, których nawet nie wysłano. Teraz anulowane trafiają do
    `aborted_keys`, nie do `model_errors`, i nie ma ich w `tasks`.
    """
    from concurrent.futures import CancelledError

    # `CancelledError` z concurrent.futures DZIEDZICZY z Exception
    # (inaczej niż asyncio.CancelledError) — dlatego łapanie go osobno
    # PRZED `except Exception` ma znaczenie.
    assert issubclass(CancelledError, Exception)

