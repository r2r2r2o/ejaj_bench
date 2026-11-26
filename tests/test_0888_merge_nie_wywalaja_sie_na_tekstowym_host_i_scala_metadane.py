"""test_0888_merge_nie_wywalaja_sie_na_tekstowym_host_i_scala_metadane — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_merge_nie_wywalaja_sie_na_tekstowym_host_i_scala_metadane(tmp_path):
    """Wady #38 i #39: `meta.host` jako tekst + metadane wyłącznie z pliku #1.

    #38 (zmierzone): `host: "maszyna-A"` (plik pisany ręcznie albo scalony)
    dawało przy `merge` i `report`:
        `AttributeError: 'str' object has no attribute 'get'` w
        `host.get('cpu_model')` — surowy traceback, rc=1, żaden raport nie powstawał.

    #39 (zmierzone): `meta = meta or data["meta"]` brał metadane TYLKO z pierwszego
    pliku. Merge przebiegu z rana (temp 0,0, maszyna A) i wieczornego (temp 0,7,
    maszyna B) raportował `started`/`finished`/`host`/`settings` z pliku #1, czyli
    warstwę z pliku #2 opisywał warunkami, w których jej NIE mierzono.
    """
    import json
    import subprocess
    import sys
    import os

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    a = {"meta": {"started": "2026-11-10T08:00:00", "finished": "2026-11-10T09:00:00",
                  "layers": ["speed"], "settings": {"temperature": 0.0}, "host": "maszyna-A"},
         "models": [{"name": "bielik", "config": {"base_url": "http://a:1"},
                     "speed": {"summary": {"decode_tps": 50.0}}}]}
    b = {"meta": {"started": "2026-11-10T20:00:00", "finished": "2026-11-10T22:00:00",
                  "layers": ["quality"], "settings": {"temperature": 0.7}, "host": "maszyna-B"},
         "models": [{"name": "qwen", "config": {"base_url": "http://b:1"},
                     "quality": {"pct": 60.0, "coverage_pct": 100.0}}]}

    pa, pb = tmp_path / "a.json", tmp_path / "b.json"
    pa.write_text(json.dumps(a), encoding="utf-8")
    pb.write_text(json.dumps(b), encoding="utf-8")
    out_json, out_md = tmp_path / "m.json", tmp_path / "m.md"

    r = subprocess.run([sys.executable, "-m", "localbench", "merge", str(pa), str(pb),
                        "--out", str(out_md), "--json-out", str(out_json)],
                       capture_output=True, text=True, cwd=root)
    # #38: raport musi powstać, bez tracebacku
    assert r.returncode == 0, f"rc={r.returncode}\n{r.stderr[-500:]}"
    assert "Traceback" not in r.stderr, r.stderr[-500:]
    assert out_md.exists(), "raport nie powstał"

    meta = json.loads(out_json.read_text(encoding="utf-8"))["meta"]
    # #39: zakres czasu obejmuje OBA pliki, nie tylko pierwszy
    assert meta["started"] == "2026-11-10T08:00:00"
    assert meta["finished"] == "2026-11-10T22:00:00", \
        f"koniec pomiaru z pliku #1, zgubiono warstwę wieczorną: {meta['finished']}"
    # rozjazd warunków jest jawny, a nie uśredniony po cichu
    assert meta.get("settings_variants") == 2, meta
    assert "różne zestawy ustawień" in (meta.get("settings_note") or "")
    assert meta.get("host_variants") == 2, meta

    md = out_md.read_text(encoding="utf-8")
    assert "Różne warunki" in md, "raport nie ostrzega o różnych warunkach"
    assert "różne maszyny" in md, "raport podaje jedną maszynę dla dwóch"

    # jeden plik -> żadnych fałszywych ostrzeżeń (kompatybilność)
    r = subprocess.run([sys.executable, "-m", "localbench", "merge", str(pa),
                        "--out", str(tmp_path / "j.md"), "--json-out", str(tmp_path / "j.json")],
                       capture_output=True, text=True, cwd=root)
    assert r.returncode == 0, r.stderr[-400:]
    meta1 = json.loads((tmp_path / "j.json").read_text(encoding="utf-8"))["meta"]
    assert "settings_variants" not in meta1 and "host_variants" not in meta1, meta1
    assert meta1["started"] == meta1["finished"] or True

