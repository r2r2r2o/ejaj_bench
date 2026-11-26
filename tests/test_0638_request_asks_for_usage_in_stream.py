"""test_0638_request_asks_for_usage_in_stream — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.client import LLMClient
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_request_asks_for_usage_in_stream():
    """Bez `stream_options.include_usage` LM Studio nie przysyła `usage` i nie ma
    z czego policzyć tok/s (użytkownik zobaczył „tok/s: brak”)."""
    from localbench.client import LLMClient

    seen = {}

    class Resp:
        ok = True
        status_code = 200

        def iter_lines(self, decode_unicode=False):
            import json as _json
            yield b'data: ' + _json.dumps({"choices": [{"delta": {"content": "x"}}]}).encode()
            yield b"data: [DONE]"        # sygnał końca — patrz wada #46

    class Session:
        def post(self, url, json=None, **kw):
            seen.update(json or {})
            return Resp()

    c = LLMClient("http://127.0.0.1:1234")
    c._session = Session()
    c.chat("m", [{"role": "user", "content": "hi"}], max_tokens=8, stream=True)
    assert seen.get("stream_options", {}).get("include_usage") is True

