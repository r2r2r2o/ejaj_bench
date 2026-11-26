"""test_0950_87_storage_wydzielony_z_quality_bez_zmiany_api — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys
from localbench.config import Settings, ModelConfig
from localbench.tasks import get_tasks

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _86_zadania():
    """Trzy zwykłe zadania tekstowe w kolejności REJESTRU (bez sandboxu)."""
    chciane = {"wiedza-stolice", "basic-dodawanie", "basic-mnozenie"}
    return [t for t in get_tasks() if t.key in chciane][:3]


def _86_baza():
    from localbench.config import ModelConfig
    from localbench.runspec import build_runspec
    zadania = _86_zadania()
    kwargs = dict(model=ModelConfig(name="m", base_url="http://127.0.0.1:8080"),
                  settings=Settings(), tasks=zadania, cs_compile=False,
                  max_tokens_cap=2400, concurrency=1, shuffle=False, shuffle_seed=42)
    return kwargs, build_runspec(**kwargs)


def test_87_storage_wydzielony_z_quality_bez_zmiany_api(tmp_path, monkeypatch):
    """„gradually extract ... storage ... while preserving working behavior"."""
    import json as _json
    from localbench import quality, result_store, runspec

    # JEDNA implementacja, nie kopia: quality udostępnia ten sam obiekt.
    assert quality._zapisz_checkpoint is result_store.zapisz_checkpoint
    # RunSpec korzysta z tej samej warstwy.
    assert runspec.load_runspec(str(tmp_path / "nie-ma.json")) is None

    zadania = _86_zadania()
    kwargs, spec = _86_baza()
    sciezka = str(tmp_path / "runspec.json")
    assert runspec.save_runspec(spec, sciezka) is True
    assert _json.loads(open(sciezka, encoding="utf-8").read())["spec_id"] == spec.spec_id
    assert not os.path.exists(sciezka + ".tmp"), "zostawił plik tymczasowy"

    ckpt = str(tmp_path / "ckpt.json")
    assert result_store.zapisz_checkpoint(
        ckpt, [{"key": "k", "_pozycja": 3}], 2, "m", 0, 0, "",
        spec=spec, states={"k": "scored"}) is True
    dane = _json.loads(open(ckpt, encoding="utf-8").read())
    assert dane["run_spec_id"] == spec.spec_id
    assert dane["planned_keys"] == [t.key for t in zadania]
    assert "_pozycja" not in dane["tasks"][0]

    # Awaria I/O jest POŁYKANA (checkpoint nie może zabić przebiegu, wada #67)
    # i sprząta `.tmp`.
    def _padnij(*a, **kw):
        raise OSError("brak miejsca")
    monkeypatch.setattr(result_store.os, "replace", _padnij)
    zly = str(tmp_path / "zly.json")
    assert result_store.zapisz_json_atomowo({"a": 1}, zly) is False
    assert not os.path.exists(zly) and not os.path.exists(zly + ".tmp")

