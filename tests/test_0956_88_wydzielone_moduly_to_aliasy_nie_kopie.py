"""test_0956_88_wydzielone_moduly_to_aliasy_nie_kopie — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_88_wydzielone_moduly_to_aliasy_nie_kopie():
    from localbench import (cli, merge_utils, progress, quality, result_store,
                            scoring)
    pary = [
        (quality, scoring, "summarize"),
        (quality, scoring, "effective_score"),
        (quality, scoring, "weight_factor"),
        (quality, scoring, "score_pct"),
        (quality, scoring, "_count_infra"),
        (quality, scoring, "_avg"),
        (quality, progress, "_progress_line"),
        (quality, progress, "_print_run_summary"),
        (quality, progress, "_use_color"),
        (cli, merge_utils, "_klucz_modelu"),
        (cli, merge_utils, "_scal_wpisy"),
        (cli, merge_utils, "_scal_metadane"),
        (cli, merge_utils, "_odswiez_wersje_zestawu"),
        (cli, merge_utils, "_entry_layers"),
    ]
    for stary, nowy, nazwa in pary:
        assert getattr(stary, nazwa) is getattr(nowy, nazwa), \
            f"{stary.__name__}.{nazwa} to KOPIA, nie alias"
    # #87: storage też jest jednym obiektem.
    assert quality._zapisz_checkpoint is result_store.zapisz_checkpoint
    assert quality.PASS_THRESHOLD == scoring.PASS_THRESHOLD == 2 / 3

