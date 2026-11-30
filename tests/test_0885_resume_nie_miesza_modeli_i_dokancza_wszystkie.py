"""test_0885_resume_nie_miesza_modeli_i_dokancza_wszystkie — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_resume_nie_miesza_modeli_i_dokancza_wszystkie(tmp_path):
    """Wada #35: `resume` brał `models[0]` i JEDEN wspólny słownik zadań.

    Zmierzone na pliku bazowym z dwoma modelami:
      * łatka dla modelu #2 trafiała do modelu #1 — `bielik` (zadanie w błędzie)
        dostawał 100,00%, bo `qwen` dokończył to samo zadanie (`key` się zgadzał),
      * zadania modelu #2 zostawały nietknięte — łatka donikąd nie docierała.

    To najgroźniejszy typ błędu w całym harnessie: wynik jest poprawnie
    sformatowany, ma właściwą liczbę zadań i **nieprawdziwą ocenę**.
    """
    import json
    import subprocess
    import sys
    import os

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    def _zadanie(score, blad=False):
        rekord = {"key": "t1", "score": score, "detail": "x",
                  "level": "B", "domain": "wiedza"}
        if blad:
            rekord["error"] = True
        return rekord

    baza = {"meta": {}, "models": [
        {"name": "bielik", "quality": {"tasks": [_zadanie(0.0, blad=True)], "pct": 0.0}},
        {"name": "qwen", "quality": {"tasks": [_zadanie(0.0, blad=True)], "pct": 0.0}},
    ]}
    # Łatka dokańcza WYŁĄCZNIE qwena.
    latka = {"meta": {}, "models": [
        {"name": "bielik", "quality": {"tasks": [_zadanie(0.0, blad=True)]}},
        {"name": "qwen", "quality": {"tasks": [_zadanie(1.0)]}},
    ]}
    # Łatka dla modelu, którego w bazie nie ma — nie może zasilić cudzych wyników.
    obca = {"meta": {}, "models": [
        {"name": "nieznany", "quality": {"tasks": [_zadanie(1.0)]}}]}

    for d in (baza, latka, obca):
        for m in d["models"]:
            m["quality"].update({"run_spec_id": "id-" + m["name"], "planned_keys": ["t1"]})

    def _plik(nazwa, dane):
        p = tmp_path / f"{nazwa}.json"
        p.write_text(json.dumps(dane), encoding="utf-8")
        return p

    b = _plik("baza", baza)

    def _resume(*latki):
        out = tmp_path / "out.json"
        r = subprocess.run([sys.executable, "-m", "localbench", "resume", str(b), *map(str, latki),
                            "--out", str(out)], capture_output=True, text=True, cwd=root)
        return r, (json.loads(out.read_text(encoding="utf-8")) if r.returncode == 0 and out.exists() else None)

    # 1) łatka qwena NIE może podnieść wyniku bielika
    r, dane = _resume(_plik("latka", latka))
    assert r.returncode == 0, r.stderr[-400:]
    modele = {m["name"]: m for m in dane["models"]}
    bielik = modele["bielik"]["quality"]
    qwen = modele["qwen"]["quality"]
    assert bielik["tasks"][0]["score"] == 0.0, \
        f"łatka qwena zmieniła wynik bielika: {bielik['tasks'][0]}"
    assert bielik.get("pct") == 0.0, f"bielik dostał {bielik.get('pct')}% z cudzej odpowiedzi"
    assert qwen["tasks"][0]["score"] == 1.0, "łatka nie dotarła do modelu, którego dotyczyła"
    assert qwen.get("pct") == 100.0, f"qwen {qwen.get('pct')}%"

    # 2) obca łatka powoduje odmowę przed zapisem — również istniejącego wyjścia.
    (tmp_path / "out.json").write_text("sentinel", encoding="utf-8")
    r, dane = _resume(_plik("obca", obca))
    assert r.returncode == 2 and "nie występuje w bazie" in r.stdout
    assert (tmp_path / "out.json").read_text(encoding="utf-8") == "sentinel"

