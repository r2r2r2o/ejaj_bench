"""test_0643_fake_200_does_not_count_as_context_reset — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.client import LLMClient
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_fake_200_does_not_count_as_context_reset():
    """LM Studio odpowiada 200 na nieznane endpointy („Returning 200 anyway”).
    Sam status 200 NIE może znaczyć, że kontekst wyczyszczono — inaczej
    `context_cleared` kłamie w każdym wyniku."""
    from localbench.client import LLMClient

    class Resp:
        ok = True
        status_code = 200
        text = '{"error": "Unexpected endpoint or method. (POST /completion). Returning 200 anyway"}'

        def json(self):
            return {"error": "Unexpected endpoint or method. (POST /completion). Returning 200 anyway"}

    class Session:
        def get(self, *a, **kw):
            return Resp()          # /props i /slots też „200 z błędem”

        def post(self, *a, **kw):
            return Resp()

    c = LLMClient("http://127.0.0.1:1234")
    c._session = Session()
    info = c.reset_context()
    assert info["cache_reset"] is False          # 200 nie wystarcza
    assert info["slots_erased"] == 0
    # Fikcyjna odpowiedź nie pozwala ustalić możliwości serwera; wymagamy
    # informacji o braku potwierdzenia, a nie kategorycznego wniosku o API.
    powod = (info.get("unsupported") or "").lower()
    assert "brak potwierdzenia erase" in powod, powod
    assert info["slots_erase_confirmed"] is False
    assert c.props() == {}                        # śmieciowy JSON nie jest propsami
    assert c.has_native_timings is False

