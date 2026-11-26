"""test_0896_raport_rozroznia_pomiar_silnika_od_szacunku — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_raport_rozroznia_pomiar_silnika_od_szacunku():
    """Wada #50: LM Studio z natywnymi `stats` był opisywany jak szacunek z zegara.

    `throughput_source` = „serwer (LM Studio /api/v0 stats)” NIE zawiera słowa
    `timings`, więc stary warunek (`"timings" not in źródło`) klasyfikował ten
    przebieg jako szacowany i nagłówek sekcji 3 twierdził: „tok/s szacowane —
    serwer bez natywnych `timings`” oraz „nie są porównywalne 1:1”. To dokładnie
    odwrotność prawdy: `/api/v0` to pomiar SILNIKA.

    Uwaga na pułapkę, która to maskowała: „LM Studio”.lower() = „lm studio”
    (ze spacją), więc test na `"lmstudio" in s` był zawsze fałszem.
    """
    import sys
    import os

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.report import write_markdown

    def _sekcja3(zrodlo) -> str:
        out = tmp_path = os.path.join(os.path.dirname(__file__), "_r50.md")
        try:
            write_markdown({"meta": {}, "models": [{
                "name": "m", "quality": None, "errors": [],
                "speed": {"throughput_source": zrodlo,
                          "prompts": {"sredni": {"prefill_tps": 100.0, "decode_tps": 20.0,
                                                 "ttft_s": 0.2}}}}]}, out)
            tekst = open(out, encoding="utf-8").read()
        finally:
            try:
                os.remove(out)
            except OSError:
                pass
        return tekst.split("## 3.")[1].split("## 4.")[0]

    silnik_lm = _sekcja3("serwer (LM Studio /api/v0 stats)")
    assert "szacowane" not in silnik_lm, silnik_lm[:300]
    assert "silnika" in silnik_lm or "/api/v0" in silnik_lm, silnik_lm[:300]

    zegar = _sekcja3("szacunek z zegara (tokeny z usage)")
    assert "szacowane" in zegar, "prawdziwy szacunek MUSI być oznaczony"

    llama = _sekcja3("serwer (timings)")
    assert "llama.cpp" in llama and "szacowane" not in llama, llama[:300]

    nic = _sekcja3("brak")
    assert "llama.cpp" not in nic, "brak źródła nie może udawać pomiaru serwera"

