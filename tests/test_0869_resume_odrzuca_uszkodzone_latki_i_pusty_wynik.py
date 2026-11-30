"""test_0869_resume_odrzuca_uszkodzone_latki_i_pusty_wynik — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_resume_odrzuca_uszkodzone_latki_i_pusty_wynik(tmp_path):
    """`resume`: uszkodzone łatki -> BŁĄD + rc=2; zero zadań po scaleniu też.

    Wady #19b (zmierzone):
      * `models: ["string"]` -> `AttributeError: 'str' object has no attribute 'get'`;
      * `quality: "nie-slownik"` -> ten sam błąd niżej, przy `.get("tasks")`;
      * `quality.tasks: "tekst"` -> iterowanie po znakach, „rekord bez 'key' pominięty”;
      * brak ANI JEDNEGO zadania po scaleniu -> `WYNIK: 0.00% (0.00/0.00 pkt ważonych)`
        i rc=0, czyli komunikat „model zdobył zero punktów” zamiast „nie ma czego scalać”.
    """
    import json
    import subprocess
    import sys
    import os

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    def _resume(tmp_path, nazwa, zawartosc, baza=None):
        baza_p = tmp_path / "base.json"
        if not baza_p.exists():
            baza_p.write_text(json.dumps(baza or {"meta": {}, "models": [
                {"name": "x", "quality": {"run_spec_id": "synthetic", "planned_keys": ["a"], "tasks": [], "pct": 0}}]}), encoding="utf-8")
        p = tmp_path / f"{nazwa}.json"
        p.write_text(json.dumps(zawartosc), encoding="utf-8")
        return subprocess.run([sys.executable, "-m", "localbench", "resume", str(baza_p), str(p),
                               "--out", str(tmp_path / f"r_{nazwa}.json")],
                              capture_output=True, text=True, cwd=root)

    r = _resume(tmp_path, "p1", {"meta": {}, "models": ["string"]})
    assert r.returncode == 2, f"rc={r.returncode}\n{r.stderr[-400:]}"
    assert "Traceback" not in r.stderr, r.stderr[-400:]
    assert "wymagany obiekt" in r.stdout, r.stdout[:300]

    r = _resume(tmp_path, "p2", {"meta": {}, "models": [{"name": "x", "quality": "nie-slownik"}]})
    assert r.returncode == 2, r.returncode
    assert "Traceback" not in r.stderr, r.stderr[-400:]
    assert "obiekt quality" in r.stdout, r.stdout[:300]

    r = _resume(tmp_path, "p3", {"meta": {}, "models": [{"name": "x", "quality": {"run_spec_id": "synthetic", "planned_keys": ["a"], "tasks": "tekst"}}]})
    assert r.returncode == 2, r.returncode
    assert "lista quality.tasks" in r.stdout, r.stdout[:300]

    # zero zadan po scaleniu: to NIE jest wynik 0,00%
    r = _resume(tmp_path, "p4", {"meta": {}, "models": [{"name": "x", "quality": {"run_spec_id": "synthetic", "planned_keys": ["a"], "tasks": [{"bez": 1}]}}]})
    assert r.returncode == 2, f"rc={r.returncode}, oczekiwano 2\n{r.stdout[-400:]}"
    assert "WYNIK: 0.00%" not in r.stdout, r.stdout[-400:]
    assert "rekord bez" in r.stdout, r.stdout[-400:]

    # Pusty wynik nie jest wynikiem 0%, także z poprawnymi deklaracjami.
    r = _resume(tmp_path, "p0", {"models": [{"name": "x", "quality": {"run_spec_id": "synthetic", "planned_keys": ["a"], "tasks": []}}]})
    assert r.returncode == 2 and "nie ma ŻADNEGO zadania" in r.stdout

    # poprawna łatka dalej działa
    r = _resume(tmp_path, "p5", {"meta": {}, "models": [{"name": "x", "quality": {
        "run_spec_id": "synthetic", "planned_keys": ["a"],
        "tasks": [{"key": "a", "score": 1.0, "level": "B", "domain": "wiedza"}]}}]})
    assert r.returncode == 0, r.stderr[-400:]
    assert "Scalono 1 zadań" in r.stdout, r.stdout[-300:]

