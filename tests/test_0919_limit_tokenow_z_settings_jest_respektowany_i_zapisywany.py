"""test_0919_limit_tokenow_z_settings_jest_respektowany_i_zapisywany — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import Settings
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_limit_tokenow_z_settings_jest_respektowany_i_zapisywany():
    """Wada #73: `max_tokens_quality` był ignorowany, a rekord kłamał o limicie.

    Zmierzone: `Settings(max_tokens_quality=10)`, zadanie `max_tokens=999`,
    `cap=32` → do serwera szło **32** (limit globalny nie był czytany),
    a w rekordzie zapisane `max_tokens: 999`. Skutki: użytkownik obniżał limit
    i nic się nie działo, a `finish_reason == "length"` nie dało się zdiagnozować.
    """
    import os
    import sys

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench import quality
    from localbench.tasks import get_task

    widziane = {}

    class Klient:
        def chat(self, model, messages, **kw):
            widziane["max_tokens"] = kw.get("max_tokens")

            class R:
                text = "x"
                out_tokens = 1
                prompt_tokens = 1
                decode_tps = 1.0
                ttft_s = 0.1
                wall_s = 0.1
                finish_reason = "stop"
                usage = {}
                reasoning = ""
            return R()

    class Model:
        served_model_name = "m"

    t = get_task("py-listy-skladane")
    zapas = t.max_tokens
    t.max_tokens = 999
    try:
        class Settings:
            temperature = 0.2
            seed = 1
            answer_chars = 600
            max_tokens_cap = 32
            max_tokens_quality = 10
            continue_on_errors = False

        rec = quality._run_one_task(Klient(), Model(), Settings(), t,
                                    cs_compile=False, max_tokens_cap=32)
        assert widziane["max_tokens"] == 10, widziane
        assert rec["max_tokens"] == 10, rec["max_tokens"]      # zapisany REALNY limit
        assert rec["max_tokens_budget"] == 999                 # deklaracja zadania
        assert rec["max_tokens_cap"] == 32

        # strona NAPRAWY: gdy globalny limit jest wysoki, rządzi cap
        class Settings2(Settings):
            max_tokens_quality = 2304

        rec2 = quality._run_one_task(Klient(), Model(), Settings2(), t,
                                     cs_compile=False, max_tokens_cap=32)
        assert widziane["max_tokens"] == 32, widziane
        assert rec2["max_tokens"] == 32
    finally:
        t.max_tokens = zapas

