"""test_0708_reset_context_does_not_fake_cleaning — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.client import LLMClient
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_reset_context_does_not_fake_cleaning(monkeypatch):
    """200 z {"error": ...} (LM Studio) NIE może być uznane za wyczyszczony kontekst."""
    from localbench.client import LLMClient

    class _R:
        ok = True

        def json(self):
            return {"error": "Unexpected endpoint or method. (POST /completion). Returning 200 anyway"}

    c = LLMClient("http://127.0.0.1:9")
    monkeypatch.setattr(c._session, "get", lambda *a, **k: _R())
    monkeypatch.setattr(c._session, "post", lambda *a, **k: _R())

    info = c.reset_context()
    assert info["cache_reset"] is False, "200 z error NIE jest wyczyszczeniem"
    assert info["slots_erased"] == 0
    assert info.get("unsupported"), "musi być informacja, dlaczego nie wyczyszczono"

