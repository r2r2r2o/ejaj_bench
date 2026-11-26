"""test_0887_porownanie_przebiegow_odmawia_dla_roznych_modeli — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_porownanie_przebiegow_odmawia_dla_roznych_modeli(tmp_path):
    """Wada #37: `tasks_version.py --runs` brał `models[0]` z obu plików.

    Dwa przebiegi z tym samym zestawem modeli, ale w INNEJ kolejności, dawały
    porównanie `bielik` (50%) z `qwen` (70%) i wniosek „+20,0 pkt proc.” —
    fałszywą informację o regresie modelu. Nic tego nie sygnalizowało.
    """
    import json
    import subprocess
    import sys
    import os

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    def _m(nazwa, pct):
        return {"name": nazwa, "quality": {"pct": pct, "tasks": [
            {"key": "a", "score": 1.0, "level": "E", "domain": "matematyka", "difficulty": 1}]}}

    a = {"meta": {}, "models": [_m("bielik", 50.0), _m("qwen", 70.0)]}
    b = {"meta": {}, "models": [_m("qwen", 70.0), _m("bielik", 50.0)]}
    c = {"meta": {}, "models": [_m("bielik", 55.0), _m("qwen", 75.0)]}

    def _plik(nazwa, dane):
        p = tmp_path / f"{nazwa}.json"
        p.write_text(json.dumps(dane), encoding="utf-8")
        return p

    pa, pb, pc = _plik("a", a), _plik("b", b), _plik("c", c)

    def _runs(x, y):
        return subprocess.run([sys.executable, "tools/tasks_version.py", "--runs", str(x), str(y)],
                              capture_output=True, text=True, cwd=root)

    # 1) różne modele na czele -> odmowa, rc=2, żadnej „różnicy”
    r = _runs(pa, pb)
    assert r.returncode == 2, f"rc={r.returncode}\n{r.stdout[-400:]}"
    assert "RÓŻNYCH modeli" in r.stdout, r.stdout[-400:]
    assert "różnica B-A" not in r.stdout, "policzono różnicę między dwoma modelami"

    # 2) ten sam model -> porównanie działa i ostrzega, że modeli jest więcej
    r = _runs(pa, pc)
    assert r.returncode == 0, r.stderr[-400:]
    assert "różnica B-A: +5.0" in r.stdout, r.stdout[-400:]
    assert "TYLKO model" in r.stdout, r.stdout[-400:]

