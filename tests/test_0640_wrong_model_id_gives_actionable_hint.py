"""test_0640_wrong_model_id_gives_actionable_hint — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.client import LLMClient
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wrong_model_id_gives_actionable_hint():
    """`name` ≠ `id` w LM Studio to najczęstsza pomyłka — komunikat musi to mówić wprost."""
    from localbench.client import LLMClient

    class Resp:
        ok = False
        status_code = 400
        text = '{"error": {"message": "model \'qbielik-4.5b\' not found"}}'

        def json(self):
            return {"error": {"message": "model 'qbielik-4.5b' not found"}}

    class ModelsResp:
        ok = True

        def json(self):
            return {"data": [{"id": "bielik-4.5b-v3.0-instruct"}]}

    class Session:
        def post(self, *a, **kw):
            return Resp()

        def get(self, *a, **kw):
            return ModelsResp()

    c = LLMClient("http://127.0.0.1:1234")
    c._session = Session()
    msg = c._error_hint(Resp(), "qbielik-4.5b")
    assert "model_id" in msg
    assert "bielik-4.5b-v3.0-instruct" in msg

