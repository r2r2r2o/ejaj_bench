"""test_0868_merge_odrzuca_uszkodzone_wpisy_bez_tracebacku — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_merge_odrzuca_uszkodzone_wpisy_bez_tracebacku(tmp_path):
    """`merge` na uszkodzonym pliku: BŁĄD + rc=2, nie surowy traceback.

    Wady #19 (zmierzone):
      * `models: ["tekst"]`  -> `AttributeError: 'str' object has no attribute 'get'`
        w `_entry_layers()` i w `report.write_markdown()` — rc=1, bez nazwy pliku;
      * `quality: "nie-slownik"` -> ten sam `AttributeError` w `write_markdown`.

    Pliki wyników produkuje ten sam harness, więc przerwany zapis albo ręczna
    edycja dają dokładnie takie dane. `merge` ma powiedzieć CO jest nie tak.
    """
    import json
    import subprocess
    import sys
    import os

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    def _merge(tmp_path, nazwa, zawartosc):
        p = tmp_path / f"{nazwa}.json"
        p.write_text(json.dumps(zawartosc), encoding="utf-8")
        return subprocess.run([sys.executable, "-m", "localbench", "merge", str(p),
                               "--out", str(tmp_path / "out.md")],
                              capture_output=True, text=True, cwd=root)

    # 1) element listy nie jest obiektem
    r = _merge(tmp_path, "m1", {"meta": {}, "models": ["to-jest-string"]})
    assert r.returncode == 2, f"rc={r.returncode}\n{r.stderr[-500:]}"
    assert "Traceback" not in r.stderr, r.stderr[-500:]
    assert "'models[0]'" in r.stdout and "str" in r.stdout, r.stdout[:300]

    # 2) quality nie jest obiektem
    r = _merge(tmp_path, "m2", {"meta": {}, "models": [{"name": "a", "quality": "nie-slownik"}]})
    assert r.returncode == 2, f"rc={r.returncode}\n{r.stderr[-500:]}"
    assert "Traceback" not in r.stderr, r.stderr[-500:]
    assert "'quality' nie jest obiektem" in r.stdout, r.stdout[:300]

    # 3) poprawny plik dalej sie scala
    r = _merge(tmp_path, "m3", {"meta": {}, "models": [{"name": "ok", "quality": {"tasks": []}}]})
    assert r.returncode == 0, r.stderr[-400:]
    assert "Scalono 1 wpisów" in r.stdout, r.stdout[:300]

