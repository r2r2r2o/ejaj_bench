"""test_0634_resume_prefers_scored_over_error — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_resume_prefers_scored_over_error(tmp_path):
    """`resume` zastępuje błąd częściową odpowiedzią i przelicza ważony wynik."""
    import json

    base_q = {
        "tasks": [
            {"key": "x", "domain": "git", "level": 6,
             "score": 0.0, "error": True},
            {"key": "y", "domain": "git", "level": 1, "score": 1.0},
        ]
    }
    patch_q = {
        "tasks": [
            {"key": "x", "domain": "git", "level": 6, "score": 0.5},
        ]
    }
    for q in (base_q, patch_q):
        q.update({"run_spec_id": "synthetic", "planned_keys": ["x", "y"]})
    base = {"meta": {}, "models": [{"name": "m", "quality": base_q}]}
    patch = {"meta": {}, "models": [{"name": "m", "quality": patch_q}]}
    b = tmp_path / "base.json"
    p = tmp_path / "patch.json"
    b.write_text(json.dumps(base), encoding="utf-8")
    p.write_text(json.dumps(patch), encoding="utf-8")

    from localbench.cli import cmd_resume

    report = tmp_path / "report.md"

    class Args:
        def __init__(self):
            self.base, self.patch = str(b), [str(p)]
            self.out, self.report = str(tmp_path / "o.json"), str(report)

    assert cmd_resume(Args()) == 0
    merged = json.loads((tmp_path / "o.json").read_text(encoding="utf-8"))
    tasks = {t["key"]: t for t in merged["models"][0]["quality"]["tasks"]}
    assert tasks["x"]["score"] == 0.5 and not tasks["x"].get("error")
    assert tasks["y"]["score"] == 1.0
    # (0.5 × 2 + 1.0 × 1) / (2 + 1) = 66.67%
    assert merged["models"][0]["quality"]["pct"] == 66.67
    assert "66.67%" in report.read_text(encoding="utf-8")

