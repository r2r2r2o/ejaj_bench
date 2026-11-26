"""test_0701_tokens_out_is_answer_length_not_prompt — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_tokens_out_is_answer_length_not_prompt(capsys):
    """`tokens_out` liczy TYLKO wygenerowaną odpowiedź, nie prompt.

    Zadanie ma prompty po kilkaset tokenów, a odpowiedzi po kilkanaście —
    pomylenie tych dwóch liczb dałoby tok/s niższy od prawdziwego.
    """
    from localbench.client import LLMResponse

    resp = LLMResponse(text="Wynik: 413", predicted_tokens=17, prompt_tokens=842)
    assert resp.out_tokens == 17, "kolumna `tok wy` musi brać predicted_tokens, nie prompt_tokens"

    # gdy serwer podał tylko usage
    resp = LLMResponse(text="x", usage={"completion_tokens": 42, "prompt_tokens": 900})
    assert resp.out_tokens == 42

