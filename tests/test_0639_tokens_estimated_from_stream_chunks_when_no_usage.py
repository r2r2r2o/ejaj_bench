"""test_0639_tokens_estimated_from_stream_chunks_when_no_usage — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.client import LLMClient
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_tokens_estimated_from_stream_chunks_when_no_usage():
    """Serwer bez `usage` — liczba fragmentów streamu jako przybliżenie (jawnie oznaczone)."""
    from localbench.client import LLMClient

    class Resp:
        ok = True
        status_code = 200

        def iter_lines(self, decode_unicode=False):
            import json as _json
            for piece in ("a", "b", "c"):
                yield b'data: ' + _json.dumps({"choices": [{"delta": {"content": piece}}]}).encode()
            # `[DONE]` jest KONIECZNE: bez niego atrapa symuluje strumień URWANY,
            # a ten od wady #46 jest błędem infrastruktury, nie odpowiedzią.
            yield b"data: [DONE]"

    class Session:
        def post(self, *a, **kw):
            return Resp()

    c = LLMClient("http://127.0.0.1:1234")
    c._session = Session()
    r = c.chat("m", [{"role": "user", "content": "hi"}], max_tokens=8, stream=True)
    assert r.raw_meta["tokens_estimated"] is True
    assert r.predicted_tokens == 3
    assert "przybliżenie" in r.raw_meta["throughput_source"]

