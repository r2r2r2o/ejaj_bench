"""test_0645_progress_line_format — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_progress_line_format(capsys):
    """Wiersz postępu: numer, litera poziomu, klucz, dziedzina, wynik TESTU,
    odpowiedź MODELU, tok/s tego zadania, tokeny i czas."""
    from localbench.quality import _progress_line, _fmt_dur
    from localbench.tasks import get_tasks

    task = get_tasks(keys=["git-commit-amend"])[0]
    rec = {"key": "x", "domain": "git", "score": 1.0, "decode_tps": 12.0,
           "tokens_out": 90, "wall_s": 7.0, "detail": "ok"}
    _progress_line(3, 10, task, [rec], 0.0, 1.0, last=rec)
    out = capsys.readouterr().out
    assert "3/10" in out
    assert "git-commit-amend" in out
    assert "100.00%" in out                   # wynik modelu w procentach (2 miejsca)
    assert "12.0" in out                      # tok/s tego zadania
    assert "ETA" not in out
    assert "ocena " not in out                # bez średniej z ± w każdym wierszu

    assert _fmt_dur(12) == "12s"
    assert _fmt_dur(185) == "3m 05s"
    assert _fmt_dur(3900) == "1h 05m"
    assert _fmt_dur(None) == "—"

