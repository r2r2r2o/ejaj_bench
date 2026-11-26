"""test_0636_throughput_estimated_when_no_native_timings — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.client import LLMClient
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_throughput_estimated_when_no_native_timings(monkeypatch):
    """LM Studio nie zwraca `timings` — tok/s liczymy z zegara i wyraźnie to oznaczamy."""
    from localbench.client import LLMClient

    class Resp:
        ok = True
        status_code = 200

        def iter_lines(self, decode_unicode=False):
            import json as _json
            yield b'data: ' + _json.dumps(
                {"choices": [{"delta": {"content": "x"}, "index": 0}]}).encode()
            yield b'data: ' + _json.dumps(
                {"choices": [], "usage": {"prompt_tokens": 100, "completion_tokens": 11}}).encode()

    class Session:
        def post(self, *a, **kw):
            return Resp()

    c = LLMClient("http://127.0.0.1:1234")
    c._session = Session()
    r = c.chat("m", [{"role": "user", "content": "hi"}], max_tokens=16, stream=True)
    assert r.raw_meta["throughput_source"].startswith("szacunek z zegara")
    assert r.predicted_tokens == 11           # z usage
    assert r.decode_tps is not None           # policzone z zegara, nie None

