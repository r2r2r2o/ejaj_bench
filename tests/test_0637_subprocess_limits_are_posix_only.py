"""test_0637_subprocess_limits_are_posix_only — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_subprocess_limits_are_posix_only(monkeypatch):
    """`preexec_fn` na Windows rzuca ValueError — bez tej bramki każde zadanie kodowe
    kończyłoby się błędem uruchomienia (a nie oceną kodu)."""
    import localbench.sandbox as sb

    monkeypatch.setattr(sb.os, "name", "nt")
    assert sb._limits_kwargs(1024) == {}          # Windows: bez preexec_fn

    monkeypatch.setattr(sb.os, "name", "posix")
    kwargs = sb._limits_kwargs(1024)
    assert "preexec_fn" in kwargs and callable(kwargs["preexec_fn"])

