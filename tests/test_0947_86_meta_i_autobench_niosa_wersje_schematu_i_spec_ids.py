"""test_0947_86_meta_i_autobench_niosa_wersje_schematu_i_spec_ids — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import Settings
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_86_meta_i_autobench_niosa_wersje_schematu_i_spec_ids():
    from localbench import autobench
    from localbench.runspec import SCHEMA_VERSION, spec_ids_from_document

    A, B = "d" * 64, "e" * 64
    doc = {"meta": {"run_spec_ids": [A]}, "models": [
        {"name": "a", "quality": {"run_spec_id": A}},
        {"name": "b", "quality": {"run_spec_id": B}}]}
    assert spec_ids_from_document(doc) == {A, B}
    assert spec_ids_from_document({"meta": {}, "models": []}) == set()
    assert spec_ids_from_document({"run_spec_id": A, "models": []}) == {A}

    meta = autobench._meta("2026-11-10", ["quality"], Settings(), doc["models"])
    assert meta["schema_version"] == SCHEMA_VERSION == 2
    assert meta["run_spec_ids"] == sorted([A, B]), \
        "autobench pisał meta bez identyfikatorów przebiegów"

