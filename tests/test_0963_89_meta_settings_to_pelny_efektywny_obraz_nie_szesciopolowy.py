"""test_0963_89_meta_settings_to_pelny_efektywny_obraz_nie_szesciopolowy — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import pathlib
from localbench.config import Settings, ModelConfig
import json
import os
import sys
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


def _89_korzen():
    import pathlib
    return pathlib.Path(__file__).resolve().parent.parent


def test_89_meta_settings_to_pelny_efektywny_obraz_nie_szesciopolowy():
    """P1: 6 pól w `meta.settings` kłamało o warunkach pomiaru."""
    import dataclasses
    from localbench import autobench, config, runner, runspec
    from localbench.config import Settings

    # Jedna definicja dla RunSpecu, runnera i autobencha (ALIAS, nie kopia).
    assert runspec.settings_snapshot is config.settings_snapshot
    s = Settings(max_tokens_quality=64, concurrency=3, shuffle_seed=7,
                 continue_on_errors=True, answer_chars=123, reasoning_effort="medium")
    pola = {f.name for f in dataclasses.fields(Settings)} - {"models"}
    d = runner._settings_dict(s, cs_compile=True)
    assert pola <= set(d), f"zginęły pola: {sorted(pola - set(d))}"
    assert "models" not in d and "api_key" not in json.dumps(d)
    assert d["max_tokens_quality"] == 64 and d["concurrency"] == 3
    assert d["shuffle_seed"] == 7 and d["continue_on_errors"] is True
    assert d["answer_chars"] == 123 and d["cs_compile"] is True
    assert d["max_tokens_cap"] == 2400 and d["reset_context_per_task"] is True
    assert d["reasoning_effort"] == "medium" and d["reasoning_budget_tokens"] == 1024
    assert list(d) == sorted(d), "snapshot musi być deterministyczny"
    assert d == config.settings_snapshot(s, cs_compile=True)

    # `autobench` nie może mieć własnej, krótszej listy pól.
    m = autobench._meta("2026-11-15", ["quality"], s, [])
    assert m["settings_schema"] == 1
    assert m["settings"] == config.settings_snapshot(s)
    assert pola <= set(m["settings"])

    # To SAMO wchodzi do zamrożonego RunSpecu (i do jego spec_id).
    kwargs, spec = _86_baza()
    # `_86_baza` celowo prosi o `shuffle=False` przy `Settings(shuffle=True)`:
    # RunSpec MUSI zamrozić argument WYWOŁANIA, nie pole obiektu. Dokładamy
    # więc te same efektywne `ekstra` — jedna funkcja daje identyczny słownik.
    efektywne = runner._settings_dict(
        kwargs["settings"], cs_compile=False, max_tokens_cap=2400,
        concurrency=1, shuffle=False, shuffle_seed=42)
    assert spec.settings == efektywne
    assert spec.settings["shuffle"] is False
    assert "sandbox_memory_mb" in spec.settings
    assert "reasoning_effort" not in spec.settings  # brak nadpisania jest celowo pomijany
    # `runner.run_all()` musi przekazywać `cs_compile` do meta.
    zrodlo = (_89_korzen() / "localbench" / "runner.py").read_text(encoding="utf-8")
    assert "_settings_dict(settings, cs_compile=bool(cs_compile))" in zrodlo
    assert '"settings_schema": 1' in zrodlo

