"""test_0853_raport_znosi_model_bez_nazwy — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_raport_znosi_model_bez_nazwy(tmp_path):
    """Raport nie może padać na `KeyError: 'name'`.

    Wada zmierzona: `report.py` brał `m["name"]` w **15 miejscach** (11 w
    cudzysłowach podwójnych, 4 w pojedynczych). Wpis modelu bez pola `name`
    — a takie potrafi powstać przy ręcznym składaniu pliku albo przy scalaniu
    z niekompletnym źródłem — wywalał CAŁY raport: `KeyError: 'name'`,
    rc=1, żadnego pliku wyjściowego.

    Warunek: raport powstaje, model bez nazwy dostaje „?” i nie wypiera
    innych modeli z tabeli.
    """
    import json
    import os
    import subprocess
    import sys

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    zad = {"key": "a", "domain": "math", "difficulty": 1, "level": 1,
           "score": 1.0, "error": False, "detail": "ok"}

    plik = tmp_path / "bez-nazwy.json"
    plik.write_text(json.dumps({"meta": {"stamp": "t"}, "models": [
        {"name": "m1", "quality": {"tasks": [dict(zad)]}},
        {"quality": {"tasks": [dict(zad, score=0.5)]}},          # bez `name`
    ]}), encoding="utf-8")

    out = tmp_path / "r.md"
    r = subprocess.run([sys.executable, "-m", "localbench", "report",
                        str(plik), "--out", str(out)],
                       capture_output=True, text=True, cwd=root)
    assert "Traceback" not in r.stderr, r.stderr[-400:]
    assert r.returncode == 0, f"rc={r.returncode}: {r.stderr[-300:]}"
    assert out.exists(), "raport nie powstał"
    tresc = out.read_text(encoding="utf-8")
    assert "m1" in tresc, "model z nazwą zniknął z raportu"
    assert "?" in tresc, "model bez nazwy nie został oznaczony"

    # `answers` na tym samym pliku też nie może padać
    r2 = subprocess.run([sys.executable, "-m", "localbench", "answers", str(plik)],
                        capture_output=True, text=True, cwd=root)
    assert "Traceback" not in r2.stderr, r2.stderr[-400:]

