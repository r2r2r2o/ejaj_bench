"""test_0961_88_podzial_zmniejszyl_quality_i_cli_bez_utraty_api — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import pathlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _88_korzen():
    import pathlib
    return pathlib.Path(__file__).resolve().parent.parent


def test_88_podzial_zmniejszyl_quality_i_cli_bez_utraty_api():
    """Mierzalny efekt: orchestrator, nie monolit; API bez zmian."""
    root = _88_korzen()
    rozmiary = {p.name: len((root / "localbench" / p.name).read_text(
        encoding="utf-8").splitlines())
        for p in (root / "localbench").glob("*.py")}
    assert rozmiary["quality.py"] < 1000, rozmiary["quality.py"]
    assert rozmiary["cli.py"] < 1350, rozmiary["cli.py"]
    for nazwa in ("scoring.py", "progress.py", "scheduling.py",
                  "merge_utils.py", "result_store.py", "runspec.py"):
        assert rozmiary.get(nazwa, 0) > 50, nazwa
    zrodlo_q = (root / "localbench" / "quality.py").read_text(encoding="utf-8")
    zrodlo_c = (root / "localbench" / "cli.py").read_text(encoding="utf-8")
    assert "def run_quality(" in zrodlo_q and "def _evaluate(" in zrodlo_q
    assert "def main(" in zrodlo_c and "def cmd_resume(" in zrodlo_c
    assert "def summarize(" not in zrodlo_q and "def _progress_line(" not in zrodlo_q
    assert "def _scal_metadane(" not in zrodlo_c
    from localbench import quality, cli
    assert callable(quality.run_quality) and callable(quality.summarize)
    assert callable(cli.main) and callable(cli._scal_metadane)

