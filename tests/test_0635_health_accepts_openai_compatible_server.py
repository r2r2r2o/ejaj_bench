"""test_0635_health_accepts_openai_compatible_server — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.client import LLMClient
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_health_accepts_openai_compatible_server(monkeypatch):
    """Serwer bez /health (LM Studio) musi być rozpoznany po /v1/models — inaczej
    `doctor` i `run` uznają żywy serwer za martwy."""
    from localbench.client import LLMClient

    class Resp:
        def __init__(self, ok, payload):
            self.ok, self._p = ok, payload

        def json(self):
            return self._p

    class Session:
        def get(self, url, timeout=None):
            if url.endswith("/health"):
                return Resp(False, {"error": "not found"})
            if url.endswith("/v1/models"):
                return Resp(True, {"data": [{"id": "m"}]})
            return Resp(False, {})

    c = LLMClient("http://127.0.0.1:1234")
    c._session = Session()
    assert c.health() == "ok (openai-compatible)"
    assert str(c.health()).startswith("ok")   # warunek używany przez doctor/run

