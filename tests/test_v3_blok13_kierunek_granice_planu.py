"""Jawny kierunek granic pełnego planu; wszystkie dane fikcyjne."""
import json
import subprocess
import sys
from pathlib import Path

from localbench.v3.complete_plan_audit import declared_plan_bounds


def fixture():
    return {
        "plan": [{"key": "synthetic", "level": 1}],
        "a": [{"key": "synthetic", "level": 1, "score": 1}],
        "b": [{"key": "synthetic", "level": 1, "score": 0}],
    }


def test_wyjscie_jawnie_opisuje_a_minus_b():
    data = fixture()
    forward = declared_plan_bounds(data)
    data["a"], data["b"] = data["b"], data["a"]
    backward = declared_plan_bounds(data)
    assert (forward["dolna_pp"], forward["gorna_pp"]) == (100, 100)
    assert (backward["dolna_pp"], backward["gorna_pp"]) == (-100, -100)
    for result in (forward, backward):
        assert "A minus B" in result["zastrzezenie"]
        assert "nie CI" in result["zastrzezenie"]
        assert result["ranking_decision"] is None


def test_cli_podaje_kierunek_i_poprawne_ograniczenia(tmp_path):
    path = tmp_path / "synthetic.json"
    path.write_text(json.dumps(fixture()), encoding="utf-8")
    cli = Path(__file__).resolve().parents[1] / "tools" / "audyt_granice_planu.py"
    proc = subprocess.run([sys.executable, str(cli), str(path)],
                          capture_output=True, text=True, timeout=30)
    assert proc.returncode == 0 and proc.stderr == ""
    data = json.loads(proc.stdout)
    assert "A minus B" in data["zastrzezenie"]
    assert data["dolna_pp"] == data["gorna_pp"] == 100
