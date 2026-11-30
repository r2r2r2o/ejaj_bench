"""test_0809_resume_zachowuje_pokrycie_i_nie_wypuszcza_przerwanego_modelu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_resume_zachowuje_pokrycie_i_nie_wypuszcza_przerwanego_modelu():
    """`localbench resume` nie może wyzerować pokrycia przerwanego przebiegu.

    Regresja: `cmd_resume` przeliczał jakość przez `summarize(tasks)` BEZ
    liczników. Anulowane zadania (`cancel()` po progu błędów) nie mają rekordu,
    więc znikały z mianownika: przebieg przerwany po 4 z 10 zadań raportował
    po scaleniu **pokrycie 100%** i model wracał do rankingu jako zwycięzca —
    czyli naprawa z B.2h była obchodzona boczną furtką. Zmierzone przed:
    40,0% → 100,0%.
    """
    import json as _json
    import tempfile as _tmp

    from localbench.cli import cmd_resume

    def rek(k, ocena):
        return {"key": k, "domain": "math", "title": k, "level": 1, "score": ocena, "detail": "ok", "error": False}

    baza = {"meta": {}, "models": [{
        "name": "m",
        "quality": {
            "run_spec_id": "synthetic", "planned_keys": [f"t{i}" for i in range(10)],
            "pct": 100.0, "score": 4.0, "max": 4.0,
            "tasks": [rek(f"t{i}", 1.0) for i in range(4)],
            "answered_tasks": 4, "total_tasks": 4,
            "expected_tasks": 10, "coverage_pct": 40.0,
            "aborted_tasks": 6, "model_errors": 0,
        },
        "swe": {}, "speed": {}, "errors": [], "timings": {},
    }]}

    with _tmp.TemporaryDirectory() as tmp:
        base = os.path.join(tmp, "base.json")
        out = os.path.join(tmp, "out.json")
        with open(base, "w", encoding="utf-8") as fh:
            _json.dump(baza, fh)

        class _Args:
            pass

        a = _Args()
        a.base, a.patch, a.out, a.report = base, [], out, None
        assert cmd_resume(a) == 0

        with open(out, encoding="utf-8") as fh:
            q = _json.load(fh)["models"][0]["quality"]

    assert q["expected_tasks"] == 10, f"mianownik skurczył się do {q['expected_tasks']}"
    assert q["coverage_pct"] == 40.0, f"pokrycie wróciło do {q['coverage_pct']}%"

    # Druga strona: gdy brakujące zadania REALNIE dokończymy łatką, pokrycie
    # musi wrócić do 100% — i nie wolno liczyć dokończonych dwa razy
    # (pierwsza wersja poprawki dawała 10/16 zamiast 10/10).
    baza["models"][0]["quality"]["aborted_keys"] = [f"t{i}" for i in range(4, 10)]
    latka = {"models": [{"name": "m", "quality": {
        "run_spec_id": "synthetic", "planned_keys": [f"t{i}" for i in range(10)],
        "tasks": [rek(f"t{i}", 1.0 if i < 6 else 0.0) for i in range(4, 10)],
        "answered_tasks": 6, "expected_tasks": 10, "coverage_pct": 60.0,
        "aborted_tasks": 0,
    }}]}
    with _tmp.TemporaryDirectory() as tmp:
        base = os.path.join(tmp, "base.json")
        patch = os.path.join(tmp, "patch.json")
        out = os.path.join(tmp, "out.json")
        with open(base, "w", encoding="utf-8") as fh:
            _json.dump(baza, fh)
        with open(patch, "w", encoding="utf-8") as fh:
            _json.dump(latka, fh)

        class _Args2:
            pass

        a2 = _Args2()
        a2.base, a2.patch, a2.out, a2.report = base, [patch], out, None
        assert cmd_resume(a2) == 0
        with open(out, encoding="utf-8") as fh:
            q2 = _json.load(fh)["models"][0]["quality"]

    assert q2["expected_tasks"] == 10, f"podwójne liczenie: mianownik {q2['expected_tasks']}"
    assert q2["coverage_pct"] == 100.0, f"pokrycie po dokończeniu {q2['coverage_pct']}%"
    assert q2["pct"] == 60.0, f"wynik po dokończeniu {q2['pct']}%"

