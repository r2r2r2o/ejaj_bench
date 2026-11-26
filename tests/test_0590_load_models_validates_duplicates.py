"""test_0590_load_models_validates_duplicates — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import load_models
import os
import pytest
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_load_models_validates_duplicates(tmp_path):
    p = tmp_path / "m.yaml"
    p.write_text("models:\n  - name: a\n  - name: a\n", encoding="utf-8")
    from localbench.config import ConfigError

    with pytest.raises(ConfigError):
        load_models(str(p))

