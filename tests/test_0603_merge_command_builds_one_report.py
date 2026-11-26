"""test_0603_merge_command_builds_one_report — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_merge_command_builds_one_report(tmp_path):
    from localbench.cli import main

    def entry(name, quality):
        return {"name": name, "speed": None, "swe": None, "errors": [],
                "quality": {"pct": quality, "score": quality / 100 * 16, "max": 16.0, "by_category": {}, "tasks": []},
                "timings": {"total_s": 1.0}}

    files = []
    for i, (name, q) in enumerate([("model-a", 80.0), ("model-b", 50.0)]):
        path = tmp_path / f"bench-{i}.json"
        path.write_text(json.dumps({"meta": {"layers": ["quality"]}, "models": [entry(name, q)]}), encoding="utf-8")
        files.append(str(path))
    out = tmp_path / "scalony.md"
    # (#89) Te dwa pliki to celowo historyczne artefakty BEZ RunSpecu. `merge`
    # jest teraz fail-closed, więc zestawienie wymaga jawnej zgody; sam test
    # nadal sprawdza, że z dwóch plików powstaje JEDEN raport z oboma modelami.
    assert main(["merge", *files, "--out", str(out), "--allow-legacy"]) == 0
    text = out.read_text(encoding="utf-8")
    assert "model-a" in text and "model-b" in text

