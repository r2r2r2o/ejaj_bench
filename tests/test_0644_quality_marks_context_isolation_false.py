"""test_0644_quality_marks_context_isolation_false — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.client import LLMClient
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_quality_marks_context_isolation_false(monkeypatch):
    """Gdy serwer nie umie czyścić kontekstu, wynik musi to pokazywać (nie milczeć)."""
    from localbench.quality import summarize
    from localbench.client import LLMClient

    class Resp:
        ok = True
        status_code = 200

        def json(self):
            return {"error": "Returning 200 anyway"}

        def iter_lines(self, decode_unicode=False):
            import json as _json
            yield b'data: ' + _json.dumps({"choices": [{"delta": {"content": "x"}}]}).encode()

    session = type("S", (), {"get": lambda *a, **k: Resp(), "post": lambda *a, **k: Resp()})()
    c = LLMClient("http://127.0.0.1:1234")
    c._session = session
    info = c.reset_context()
    rec = {"key": "a", "domain": "git", "difficulty": 1, "score": 1.0,
           "context_cleared": bool(info.get("slots_erased") or info.get("cache_reset")),
           "context_reset_unsupported": info.get("unsupported")}
    s = summarize([rec])
    assert s["context_isolation_ok"] is False
    assert s["context_cleared_tasks"] == 0
    notka = (s["context_reset_note"] or "").lower()
    assert "brak /slots" in notka or "nie da się skasować" in notka, notka

