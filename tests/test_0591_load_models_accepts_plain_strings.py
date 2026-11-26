"""test_0591_load_models_accepts_plain_strings — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import load_models
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_load_models_accepts_plain_strings(tmp_path):
    p = tmp_path / "m.yaml"
    p.write_text("models:\n  - a\n  - name: b\n    base_url: http://x:1\n", encoding="utf-8")
    models = load_models(str(p))
    assert [m.name for m in models] == ["a", "b"]
    assert models[1].base_url == "http://x:1"

