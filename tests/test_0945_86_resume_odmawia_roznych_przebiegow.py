"""test_0945_86_resume_odmawia_roznych_przebiegow — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _86_plik(tmp_path, nazwa, sid, model="m", plan=None, legacy=False):
    q = {"tasks": [{"key": "k1", "domain": "git", "difficulty": 1, "level": 1,
                    "score": 1.0, "detail": "ok"}]}
    if not legacy:
        q.update({"schema_version": 2, "run_spec_id": sid,
                  "planned_keys": plan or ["k1", "k2"],
                  "states_schema": ["pending", "running", "scored", "error", "skipped"]})
    p = tmp_path / nazwa
    p.write_text(json.dumps({"meta": {}, "models": [{"name": model, "quality": q}]}),
                 encoding="utf-8")
    return str(p)


class _86Args:
    def __init__(self, base, patch, out, allow_legacy=False):
        self.base, self.patch, self.out = base, patch, out
        self.report, self.allow_legacy = None, allow_legacy


def test_86_resume_odmawia_roznych_przebiegow(tmp_path, monkeypatch, capsys):
    """FAIL-CLOSED: inny RunSpec / inny model / inny plan → rc=2, bez pliku."""
    from localbench import cli
    monkeypatch.setattr(cli, "_odswiez_wersje_zestawu", lambda *a, **k: None)
    A, B = "a" * 64, "b" * 64
    baza = _86_plik(tmp_path, "baza.json", A)
    przypadki = {
        "inny RunSpec (model/config/grader)": _86_plik(tmp_path, "inny.json", B),
        "inny plan zadań": _86_plik(tmp_path, "plan.json", A, plan=["k1", "k2", "k3"]),
        "inna nazwa modelu przy tym samym hashu":
            _86_plik(tmp_path, "model.json", A, model="inny-model"),
        "historyczny patch do nowego wyniku":
            _86_plik(tmp_path, "legacy.json", A, legacy=True),
    }
    for opis, patch in przypadki.items():
        out = str(tmp_path / f"out_{opis[:4]}.json")
        rc = cli.cmd_resume(_86Args(baza, [patch], out))
        assert rc == 2, f"{opis}: resume powinno odmówić, rc={rc}"
        assert not os.path.exists(out), f"{opis}: powstał skażony plik"
        tekst = capsys.readouterr().out
        assert "BŁĄD" in tekst, opis

    # Jawna zgoda na historyczny artefakt jest możliwa, ale oznaczona.
    out = str(tmp_path / "legacy_ok.json")
    assert cli.cmd_resume(_86Args(baza, [przypadki["historyczny patch do nowego wyniku"]],
                                  out, allow_legacy=True)) == 0
    scalone = json.load(open(out, encoding="utf-8"))
    assert scalone["meta"]["run_spec_ids"] == [A]
    assert scalone["meta"]["schema_version"] == 2
    assert scalone["models"][0]["quality"]["run_spec_id"] == A, \
        "resume zgubiło tożsamość przebiegu"

