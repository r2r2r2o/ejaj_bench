"""test_0897_odpowiedz_nie_streamowa_bez_sygnalu_konca_to_blad — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.client import LLMClient, LLMError
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_odpowiedz_nie_streamowa_bez_sygnalu_konca_to_blad():
    """Wada #48: ścieżka `stream=False` miała dwa błędy naraz.

    1) Serwer ignoruje `stream: false` i odpowiada SSE — tekst był doklejany
       DWA razy (raz z `parts`, raz przez `data["choices"]`):
       „Odpowiedz jest dobra.Odpowiedz jest dobra.”
    2) Brak `finish_reason`/`[DONE]`/`usage`/`timings` był akceptowany jako
       pełna odpowiedź — dokładnie ta sama klasa błędu co #46, tylko w drugiej
       ścieżce klienta (tam poprawka nie sięgała).
    """
    import json
    import sys
    import os

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.client import LLMClient, LLMError

    class _Resp:
        status_code = 200
        ok = True

        def __init__(self, body: str) -> None:
            self.text = body

        def json(self):
            return json.loads(self.text)          # ValueError dla SSE, jak w requests

    class _Session:
        headers: dict = {}

        def __init__(self, body: str) -> None:
            self.body = body

        def post(self, *a, **k):
            return _Resp(self.body)

        def get(self, *a, **k):
            raise RuntimeError("nie powinno być wołane")

    def _klient(body: str) -> LLMClient:
        c = LLMClient("http://test", timeout=5)
        c.use_v0 = False
        c._server_kind = "openai"
        c._session = _Session(body)
        return c

    def _chat(body: str):
        return _klient(body).chat("m", [{"role": "user", "content": "x"}], stream=False)

    c1 = "data: " + json.dumps({"choices": [{"delta": {"content": "Odpowiedz"}}]})
    c2 = "data: " + json.dumps({"choices": [{"delta": {"content": " jest dobra."}}]})

    # a) SSE + `[DONE]` — poprawna odpowiedź, tekst DOKŁADNIE raz
    r = _chat("\n\n".join([c1, c2, "data: [DONE]"]) + "\n\n")
    assert r.text == "Odpowiedz jest dobra.", f"tekst zdublowany: {r.text!r}"

    # b) SSE bez żadnego sygnału końca — błąd infrastruktury, nie „odpowiedź”
    try:
        r = _chat("\n\n".join([c1, c2]) + "\n\n")
    except LLMError as exc:
        assert "przerwana odpowiedź" in str(exc), exc
    else:
        raise AssertionError(f"urwane SSE wróciło jako odpowiedź: {r.text!r}")

    # c) zwykły JSON z kompletem — działa jak dotąd
    ok = json.dumps({"choices": [{"message": {"content": "Wynik to 42"},
                                  "finish_reason": "stop"}],
                     "usage": {"completion_tokens": 3, "prompt_tokens": 9}})
    assert _chat(ok).text == "Wynik to 42"

    # d) zwykły JSON BEZ sygnału końca — też błąd
    zly = json.dumps({"choices": [{"message": {"content": "Wynik to"}}]})
    try:
        _chat(zly)
    except LLMError:
        pass
    else:
        raise AssertionError("JSON bez finish_reason/usage wrócił jako odpowiedź")

