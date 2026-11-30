"""test_0946_86_resume_przyjmuje_dokonczenie_tego_samego_przebiegu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class _86Args:
    def __init__(self, base, patch, out, allow_legacy=False):
        self.base, self.patch, self.out = base, patch, out
        self.report, self.allow_legacy = None, allow_legacy


def test_86_resume_przyjmuje_dokonczenie_tego_samego_przebiegu(tmp_path, monkeypatch):
    """Szkielet z jawnym planem i ID + checkpoint → kontynuacja."""
    from localbench import cli
    monkeypatch.setattr(cli, "_odswiez_wersje_zestawu", lambda *a, **k: None)
    A = "c" * 64
    baza = tmp_path / "bench.json"
    baza.write_text(json.dumps({"meta": {}, "models": [
        {"name": "m", "quality": {"run_spec_id": A, "planned_keys": ["k1", "k2"], "tasks": [], "states": {"k1": "pending", "k2": "pending"}}}]}), encoding="utf-8")
    ckpt = tmp_path / "checkpoint.json"
    ckpt.write_text(json.dumps({
        "format": 1, "schema_version": 2, "model": "m", "total": 2,
        "run_spec_id": A, "planned_keys": ["k1", "k2"],
        "states": {"k1": "scored", "k2": "pending"},
        "tasks": [{"key": "k1", "domain": "git", "level": 1,
                   "score": 1.0, "detail": "ok"}]}), encoding="utf-8")
    out = str(tmp_path / "out.json")
    assert cli.cmd_resume(_86Args(str(baza), [str(ckpt)], out)) == 0
    wynik = json.load(open(out, encoding="utf-8"))
    q = wynik["models"][0]["quality"]
    assert q["run_spec_id"] == A, "checkpoint nie przekazał tożsamości"
    assert q["planned_keys"] == ["k1", "k2"]
    assert q["states"]["k1"] == "scored" and q["states"]["k2"] == "pending"
    assert wynik["meta"]["run_spec_ids"] == [A]

