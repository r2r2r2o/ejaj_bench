"""test_0642_report_marks_estimated_throughput — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import pathlib
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_report_marks_estimated_throughput():
    """Raport nie może twierdzić „pomiary llama.cpp”, gdy tok/s są szacowane."""
    from localbench.report import write_markdown

    results = {
        "meta": {"started_at": "2026-01-01T00:00:00", "finished_at": "2026-01-01T00:10:00"},
        "models": [{
            "name": "m", "errors": [],
            "speed": {"throughput_source": "szacunek z zegara (tokeny z usage)",
                      "summary": {"decode_tps": 12.0},
                      "prompts": {"krotki": {"prefill_tps": 50.0, "decode_tps": 12.0,
                                             "ttft_s": 0.5, "cpu_pct_median": None,
                                             "rss_mb_max": None}}},
            "quality": None, "swe": None,
        }],
    }
    import tempfile, pathlib
    out = pathlib.Path(tempfile.mkdtemp()) / "r.md"
    write_markdown(results, str(out))
    text = out.read_text(encoding="utf-8")
    assert "szacowane" in text.split("## 3.")[1].split("## 4.")[0]
    assert "nie są porównywalne 1:1" in text

