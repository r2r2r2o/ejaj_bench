"""test_0941_86_runspec_jest_niezmienny_i_hash_rozroznia_kazdy_wymiar_pomiaru — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import ModelConfig, Settings
import os
import pytest
import sys
from localbench.tasks import get_tasks
pytestmark = [pytest.mark.slow]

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


def test_86_runspec_jest_niezmienny_i_hash_rozroznia_kazdy_wymiar_pomiaru():
    """Immutable + kompletna tożsamość: model, config, plan, kolejność, grader."""
    from dataclasses import FrozenInstanceError
    from localbench import runspec as rs
    from localbench.config import ModelConfig
    from localbench.runspec import build_runspec

    kwargs, s0 = _86_baza()
    # (a) determinizm: ten sam plan → ten sam identyfikator
    assert build_runspec(**kwargs).spec_id == s0.spec_id
    assert len(s0.spec_id) == 64
    assert s0.schema_version == 2
    assert tuple(s0.planned_keys) == tuple(t.key for t in kwargs["tasks"])
    # (b) frozen: nie wolno podmienić planu po fakcie
    with pytest.raises(FrozenInstanceError):
        s0.planned_keys = ("oszustwo",)

    # (c) KONTRPRZYKŁADY — każda zmiana wpływająca na pomiar zmienia hash
    zadania = kwargs["tasks"]
    przypadki = {
        "inny model": {**kwargs, "model": ModelConfig(name="inny", base_url="http://x")},
        "inny alias modelu": {**kwargs, "model": ModelConfig(name="m", model_id="alias")},
        "inny serwer": {**kwargs, "model": ModelConfig(name="m", base_url="http://inny:1")},
        "inna temperatura": {**kwargs, "settings": Settings(temperature=0.7)},
        "inny seed": {**kwargs, "settings": Settings(seed=7)},
        "inny limit globalny": {**kwargs, "settings": Settings(max_tokens_quality=64)},
        "inny cap": {**kwargs, "max_tokens_cap": 128},
        "inny plan zadań": {**kwargs, "tasks": zadania[:2]},
        "inna kolejność": {**kwargs, "tasks": list(reversed(zadania))},
        "inny shuffle_seed": {**kwargs, "shuffle_seed": 7},
        "inny concurrency": {**kwargs, "concurrency": 3},
        "inny cs_compile": {**kwargs, "cs_compile": True},
    }
    for opis, kw in przypadki.items():
        assert build_runspec(**kw).spec_id != s0.spec_id, f"hash NIE widzi: {opis}"

    # (d) evaluator / scoring identity też wchodzi do hasha. `GRADER_VERSION`
    # jest częścią zamrożonego manifestu — zmiana mechanizmu oceniania to
    # inny pomiar, nawet przy identycznych promptach (casus #85).
    rs._manifest_snapshot.cache_clear()
    pierwotny = rs.GRADER_VERSION
    try:
        rs.GRADER_VERSION = "inny-grader-v9"
        s_grader = build_runspec(**kwargs)
        assert s_grader.spec_id != s0.spec_id, "hash nie widzi zmiany gradera"
        assert s_grader.scoring["grader_version"] == "inny-grader-v9"
    finally:
        rs.GRADER_VERSION = pierwotny
        rs._manifest_snapshot.cache_clear()

    # (e) komplet pól tożsamości, bez sekretu
    assert "api_key" not in s0.model
    assert s0.model["name"] == "m"
    assert "temperature" in s0.settings and "concurrency" in s0.settings
    assert "shuffle_seed" in s0.settings and "answer_chars" in s0.settings
    assert "content_hash" in s0.scoring and "rubric_hash" in s0.scoring
    assert set(s0.states) == {"pending", "running", "scored", "error", "skipped"}

