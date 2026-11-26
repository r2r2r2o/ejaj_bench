"""test_0592_settings_env_override — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import load_settings
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_settings_env_override(monkeypatch):
    monkeypatch.setenv("BENCH_SEED", "7")
    assert load_settings().seed == 7

