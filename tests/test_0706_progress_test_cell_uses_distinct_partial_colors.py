"""test_0706_progress_test_cell_uses_distinct_partial_colors — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import pytest
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


@pytest.mark.parametrize(("score", "label", "ansi"), [
    (0.5, "± 50%", "\x1b[38;5;166m"),
    (0.75, "± 75%", "\x1b[93m"),
    (0.0, "-", "\x1b[91m"),
])
def test_progress_test_cell_uses_distinct_partial_colors(monkeypatch, capsys, score, label, ansi):
    from types import SimpleNamespace

    from localbench import quality

    monkeypatch.setattr(quality, "_use_color", lambda: True)
    monkeypatch.setenv("TERM", "xterm-256color")
    task = SimpleNamespace(key="zadanie", domain="logika", level=1)
    record = {"score": score}
    quality._progress_line(1, 1, task, [record], 1.0, 0.0, last=record)
    assert f"{ansi}{label}\x1b[0m" in capsys.readouterr().out

