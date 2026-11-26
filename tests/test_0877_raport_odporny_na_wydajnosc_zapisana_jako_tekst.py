"""test_0877_raport_odporny_na_wydajnosc_zapisana_jako_tekst — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_raport_odporny_na_wydajnosc_zapisana_jako_tekst(tmp_path):
    """`decode_tps: "150.5"` nie może wywalić raportu ani sfałszować rankingu.

    Wada #26 (zmierzona):
      * `decode_tps` jako tekst -> `ValueError: Unknown format code 'f' for object
        of type 'str'` w sekcji „Najszybszy (decode)” — cały raport;
      * `coding_pct`/`language_pct` jako tekst -> `max()` porównuje TEKSTY, więc
        `"45.5" > "100.0"`. Ranking wskazywał **gorszy** model jako najlepszy
        i nie zgłaszał żadnego błędu — cichy zły werdykt jest groźniejszy niż wyjątek.
    """
    from localbench.report import write_markdown

    def _model(nazwa, pct, coding, speed):
        return {"name": nazwa, "config": {}, "errors": [], "timings": {}, "swe": None,
                "speed": {"ok": True, "summary": speed} if speed else None,
                "quality": {"ok": True, "pct": pct, "score": 1.0, "max": 2.0,
                            "coverage_pct": 100.0, "coding_pct": coding, "coding_tasks": 10,
                            "by_domain": {}, "by_category": {}, "by_difficulty": {}}}

    # 1) wydajność jako tekst — nie może rzucić
    res = {"meta": {"started": "x", "finished": "y", "layers": ["speed", "quality"],
                    "version": "1.0.0", "settings": {}, "host": {}},
           "models": [_model("m1", 50.0, "45.5",
                             {"decode_tps": "150.5", "prefill_tps": 100.0, "ttft_s": 0.1})]}
    out = tmp_path / "speed.md"
    write_markdown(res, str(out))
    assert out.exists()

    # 2) ranking po tekście: gorszy ("45.5") vs lepszy (100.0) — wygrać musi lepszy
    res = {"meta": {"started": "x", "finished": "y", "layers": ["quality"],
                    "version": "1.0.0", "settings": {}, "host": {}},
           "models": [_model("gorszy", 45.5, "45.5", None),
                      _model("lepszy", 100.0, 100.0, None)]}
    out = tmp_path / "rank.md"
    tresc = open(write_markdown(res, str(out)), encoding="utf-8").read()
    linia = next(ln for ln in tresc.splitlines() if "kompetencjach programistycznych" in ln)
    assert "`lepszy`" in linia, f"ranking po tekście wybrał gorszy model: {linia}"
    assert "100.00%" in linia, linia

