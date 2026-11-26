"""test_0960_88_merge_utils_zachowuje_reguly_scalania — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_88_merge_utils_zachowuje_reguly_scalania():
    """Dwa serwery o tej samej nazwie to NIE ten sam model (wada #35/#39)."""
    from localbench import cli, merge_utils
    a = {"name": "bielik", "config": {"base_url": "http://a:1"}}
    b = {"name": "bielik", "config": {"base_url": "http://b:1/"}}
    assert merge_utils._klucz_modelu(a) != merge_utils._klucz_modelu(b)
    assert merge_utils._klucz_modelu(a) == merge_utils._klucz_modelu(
        {"name": "BIELIK", "config": {"base_url": "http://a:1/"}})

    merged = [{"name": "m", "config": {"base_url": "http://a:1"},
               "quality": {"pct": 10.0}, "errors": ["pad"]}]
    nowe, uzup = merge_utils._scal_wpisy(merged, [
        {"name": "m", "config": {"base_url": "http://a:1"},
         "quality": {"pct": 99.0}, "speed": {"summary": {}}}])
    assert nowe == 0 and uzup == 1
    assert merged[0]["quality"]["pct"] == 10.0, "pomiary się zmieszały!"
    assert merged[0]["speed"]["summary"] == {}

    meta = merge_utils._scal_metadane(
        [{"started": "2026-01-01T08:00", "settings": {"temperature": 0.0}},
         {"started": "2026-01-01T20:00", "settings": {"temperature": 0.7}}],
        {"started": "2026-01-01T08:00", "settings": {"temperature": 0.0}})
    assert meta["settings_variants"] == 2 and meta["started"] == "2026-01-01T08:00"
    # `_entry_layers` sprawdza truthiness: pusty `{}` to warstwa NIEZMIERZONA.
    assert merge_utils._entry_layers({"speed": {"summary": {}}, "quality": None}) == ["speed"]
    assert merge_utils._entry_layers({"speed": {}, "quality": {"pct": 1.0}}) == ["quality"]
    # Alias w cli musi być podmienialny (testy #86/#87 to robią).
    assert cli._odswiez_wersje_zestawu is merge_utils._odswiez_wersje_zestawu

