"""test_0786_limits_kwargs_bezpieczne_poza_posix — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_limits_kwargs_bezpieczne_poza_posix(monkeypatch):
    """Poza POSIX `_limits_kwargs` musi zwracac pusty slownik, nie wywalac sie."""
    from localbench import sandbox

    class _FakeOS:
        name = "nt"

    monkeypatch.setattr(sandbox, "os", _FakeOS)
    assert sandbox._limits_kwargs(512) == {}

