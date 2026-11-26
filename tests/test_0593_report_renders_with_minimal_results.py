"""test_0593_report_renders_with_minimal_results — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_report_renders_with_minimal_results(tmp_path):
    from localbench.report import write_markdown

    results = {
        "meta": {"started": "a", "finished": "b", "layers": ["speed"], "version": "1.0.0",
                 "settings": {}, "host": {"cpu_model": "Mock CPU", "cpu_count": 8, "ram_gb": 32}},
        "models": [{
            "name": "mock",
            "speed": {"summary": {"prefill_tps": 400.0, "decode_tps": 50.0, "ttft_s": 0.05},
                      "prompts": {"sredni": {"prefill_tps": 400.0, "decode_tps": 50.0,
                                             "decode_tps_p90": 55.0, "decode_min": 45.0,
                                             "ttft_s": 0.05, "cpu_pct_median": 700.0, "rss_mb_max": 5000.0}}},
            "quality": None, "swe": None, "timings": {"total_s": 12.0}, "errors": [],
        }],
    }
    out = write_markdown(results, str(tmp_path / "r.md"))
    text = open(out, encoding="utf-8").read()
    assert "# Benchmark lokalnych modeli LLM" in text
    assert "mock" in text and "50.0" in text

