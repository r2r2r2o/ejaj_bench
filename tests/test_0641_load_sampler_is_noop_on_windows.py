"""test_0641_load_sampler_is_noop_on_windows — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_load_sampler_is_noop_on_windows(monkeypatch):
    """Windows nie ma `ps -eo ...`; sampler nie może udawać pomiaru ani sypać wyjątkami
    w wątku tła (wcześniej próbkował 5x/s zawodnym procesem i dawał CPU/RAM = 0)."""
    from localbench.client import ProcessLoadSampler

    monkeypatch.setattr("os.name", "nt")
    s = ProcessLoadSampler()
    s.start()
    s.join(timeout=5)
    assert not s.is_alive()
    assert s.samples == []                       # brak fałszywych zer
    assert s.stop() == {"cpu_pct_median": None, "rss_mb_max": None}

