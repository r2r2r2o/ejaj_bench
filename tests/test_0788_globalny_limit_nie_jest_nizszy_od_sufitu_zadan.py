"""test_0788_globalny_limit_nie_jest_nizszy_od_sufitu_zadan — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import Settings
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_globalny_limit_nie_jest_nizszy_od_sufitu_zadan():
    """`max_tokens_cap` nie może być niższy niż `max_tokens_quality`."""
    from localbench.config import Settings

    ustawienia = Settings()
    assert ustawienia.max_tokens_cap >= ustawienia.max_tokens_quality

