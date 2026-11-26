"""test_0884_merge_scala_ten_sam_model_z_roznych_przebiegow — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_merge_scala_ten_sam_model_z_roznych_przebiegow(tmp_path):
    """Wada #34: `merge` zostawiał DWA wpisy tego samego modelu.

    Zmierzone na dwóch plikach z jednym modelem (`bielik` @ ten sam `base_url`):
    tabela miała dwa wiersze, każdy z połową danych, a werdykt brzmiał
    „Najlepszy: bielik” — czyli model porównany sam ze sobą. Przy `# | 1 | bielik
    | - | - ` i `2 | bielik | - | -` raport nie zawierał ANI JEDNEJ zmierzonej
    liczby, choć oba przebiegi je miały.

    Reguła: łączymy po (nazwa, `config.base_url`) i **uzupełniamy tylko puste
    warstwy**. Dwa pomiary tej samej warstwy nigdy się nie mieszają — wartość
    z drugiego pliku nie nadpisuje zmierzonej wcześniej, bo taka liczba nie
    pochodzi z żadnego pojedynczego przebiegu.
    """
    import json
    import subprocess
    import sys
    import os

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    url = "http://127.0.0.1:8080"

    speed = {"meta": {}, "models": [{
        "name": "bielik", "config": {"base_url": url},
        "speed": {"summary": {"decode_tps": 50.0, "prefill_tps": 900.0, "ttft_s": 0.12}},
        "quality": None}]}
    quality = {"meta": {}, "models": [{
        "name": "bielik", "config": {"base_url": url},
        "speed": None, "quality": {"pct": 61.5, "coverage_pct": 100.0}}]}
    inny_serwer = {"meta": {}, "models": [{
        "name": "bielik", "config": {"base_url": "http://127.0.0.1:8081"},
        "quality": {"pct": 40.0, "coverage_pct": 100.0}}]}
    sprzeczny = {"meta": {}, "models": [{
        "name": "bielik", "config": {"base_url": url},
        "speed": {"summary": {"decode_tps": 52.0}}}]}

    def _plik(nazwa, dane):
        p = tmp_path / f"{nazwa}.json"
        p.write_text(json.dumps(dane), encoding="utf-8")
        return p

    a = _plik("speed", speed)
    b = _plik("quality", quality)
    c = _plik("inny", inny_serwer)
    d = _plik("sprzeczny", sprzeczny)

    def _merge(*pliki):
        out = tmp_path / "scalony.json"
        r = subprocess.run([sys.executable, "-m", "localbench", "merge", *map(str, pliki),
                            "--out", str(tmp_path / "scalony.md"), "--json-out", str(out)],
                           capture_output=True, text=True, cwd=root)
        return r, (json.loads(out.read_text(encoding="utf-8")) if out.exists() else None)

    # 1) ta sama nazwa + ten sam serwer, różne warstwy -> JEDEN wpis z obiema
    r, dane = _merge(a, b)
    assert r.returncode == 0, r.stderr[-400:]
    assert len(dane["models"]) == 1, f"zostało {len(dane['models'])} wpisów zamiast 1"
    wpis = dane["models"][0]
    assert wpis["speed"]["summary"]["decode_tps"] == 50.0
    assert wpis["quality"]["pct"] == 61.5
    md = (tmp_path / "scalony.md").read_text(encoding="utf-8")
    assert md.count("**bielik**") == 1, "model pokazany w tabeli więcej niż raz"
    assert "Brak danych do werdyktu" not in md, "werdykt pusty mimo kompletu danych"

    # 2) ta sama nazwa, INNY serwer -> dwa osobne wpisy (to nie ten sam model)
    r, dane = _merge(a, c)
    assert r.returncode == 0, r.stderr[-400:]
    assert len(dane["models"]) == 2, "scalono modele z dwóch różnych serwerów"

    # 3) sprzeczny pomiar tej samej warstwy -> pierwszy zostaje, bez mieszania
    r, dane = _merge(a, d)
    assert r.returncode == 0, r.stderr[-400:]
    assert dane["models"][0]["speed"]["summary"]["decode_tps"] == 50.0, \
        "późniejszy plik nadpisał zmierzony wynik"

