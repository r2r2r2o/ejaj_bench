"""Brak niepoprawnych agregatów po resume; fikcyjne dane, bez zmian scorera."""
import json
import subprocess
import sys
from copy import deepcopy

import pytest

from localbench import cli, sandbox_stamp
from proc_zegar import zegar


def _model(name, records):
    return {"name": name, "quality": {"run_spec_id": "id-" + name,
        "planned_keys": ["x", "y"], "tasks": records}}


def _rec(key, score, level=1):
    return {"key": key, "score": score, "domain": "fake", "level": level}


@pytest.mark.parametrize("model_index", [0, 1])
@pytest.mark.parametrize("kind", ["percent", "sum", "weighted"])
def test_skonczone_rekordy_z_niefinitywnym_agregatem_odmowa_przed_zapisem(
        tmp_path, monkeypatch, capsys, model_index, kind):
    base = {"models": [_model("A", [_rec("x", .5)]), _model("B", [_rec("x", .5)])]}
    if kind == "percent":  # punkty finite, mnożenie przez 100 przepełnia pct
        records = [_rec("x", 1e308)]
    elif kind == "sum":
        records = [_rec("x", 1e308), _rec("y", 1e308)]
    else:  # waga poziomu U to 2
        records = [_rec("x", 1e308, 6)]
    base["models"][model_index]["quality"]["tasks"] = records
    patch = deepcopy(base)
    a,b,out,md = (tmp_path / n for n in ("a.json", "b.json", "out.json", "report.md"))
    a.write_text(json.dumps(base), encoding="utf-8")
    b.write_text(json.dumps(patch), encoding="utf-8")
    out.write_text("JSON_SENTINEL"); md.write_text("MD_SENTINEL")
    monkeypatch.setattr(cli, "_odswiez_wersje_zestawu", lambda *_: None)
    monkeypatch.setattr(sandbox_stamp, "ensure_sandbox_status", lambda *_: None)
    rc = cli.main(["resume", str(a), str(b), "--out", str(out), "--report", str(md)])
    text = capsys.readouterr().out
    assert rc == 2 and "BŁĄD" in text and "skończon" in text
    assert out.read_text() == "JSON_SENTINEL" and md.read_text() == "MD_SENTINEL"


def test_rzeczywisty_cli_odmawia_agregatu_przed_zapisem(tmp_path):
    data = {"models": [_model("A", [_rec("x", 1e308)])]}
    a, b, out, md = (tmp_path / n for n in ("a.json", "b.json", "out.json", "report.md"))
    for path in (a, b):
        path.write_text(json.dumps(data), encoding="utf-8")
    out.write_text("JSON_SENTINEL"); md.write_text("MD_SENTINEL")
    proc = subprocess.run([sys.executable, "-m", "localbench", "resume", str(a), str(b),
                           "--out", str(out), "--report", str(md)],
                          capture_output=True, text=True, timeout=zegar(30))
    assert proc.returncode == 2 and "skończon" in proc.stdout
    assert "Traceback" not in proc.stderr
    assert out.read_text() == "JSON_SENTINEL" and md.read_text() == "MD_SENTINEL"


def test_resume_odmawia_wartosci_spoza_zakresu_przed_zapisem(
        tmp_path, monkeypatch, capsys):
    base = {"models": [_model("A", [_rec("x", 1.1)])]}
    a,b,out = (tmp_path / n for n in ("a.json", "b.json", "out.json"))
    for path in (a, b): path.write_text(json.dumps(base), encoding="utf-8")
    monkeypatch.setattr(cli, "_odswiez_wersje_zestawu", lambda *_: None)
    monkeypatch.setattr(sandbox_stamp, "ensure_sandbox_status", lambda *_: None)
    assert cli.main(['resume', str(a), str(b), '--out', str(out)]) == 2
    assert 'score' in capsys.readouterr().out and not out.exists()
