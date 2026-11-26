"""test_0959_88_scheduling_rozroznia_kolejnosc_i_concurrency — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import ModelConfig, Settings
from localbench.tasks import get_tasks
import os
import pytest
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_88_scheduling_rozroznia_kolejnosc_i_concurrency(tmp_path):
    """Plan jest zamrożony: inny seed, inny --jobs, inny filtr = inny RunSpec."""
    from localbench.config import ModelConfig
    from localbench.scheduling import przygotuj_plan
    from localbench.tasks import get_tasks

    # Rozgrzej cache manifestu raz (compute_manifest trwa ~18 s).
    from localbench.runspec import _manifest_snapshot
    _manifest_snapshot()
    klucze = [t.key for t in get_tasks()[:6]]
    baza = dict(model=ModelConfig(name="m"), settings=Settings(),
                categories=None, keys=klucze, domains=None, cs_compile=False,
                max_tokens_cap=2400, concurrency=1, shuffle=False,
                shuffle_seed=42, checkpoint_path=None)
    p0 = przygotuj_plan(**baza)
    assert [t.key for t in p0.tasks] == klucze, "shuffle=False ma zostawić rejestr"
    assert p0.total == len(klucze)
    assert p0.spec.planned_keys == tuple(klucze)
    assert set(p0.states.values()) == {"pending"} and len(p0.states) == len(klucze)
    assert p0.runspec_path is None and not list(tmp_path.glob("runspec-*.json"))

    rozne = {
        "inny shuffle_seed": {**baza, "shuffle_seed": 7},
        "inny concurrency": {**baza, "concurrency": 3},
        "inny plan": {**baza, "keys": klucze[:4]},
        "inny cap": {**baza, "max_tokens_cap": 64},
    }
    for opis, kw in rozne.items():
        assert przygotuj_plan(**kw).spec.spec_id != p0.spec.spec_id, opis
    # Inny seed rzeczywiście zmienia KOLEJNOŚĆ WYSYŁANIA, nie tylko hash.
    # `plan.interleave` tasuje grupy równego kosztu dopiero powyżej 8 zadań
    # (len(uporządkowane) > 8) — przy 6 zadaniach seed celowo nie przestawia
    # planu, więc bierzemy 12. To udokumentowane zachowanie, nie regresja.
    klucze12 = [t.key for t in get_tasks()[:12]]
    p1 = przygotuj_plan(**{**baza, "keys": klucze12, "shuffle": True,
                           "shuffle_seed": 1})
    p2 = przygotuj_plan(**{**baza, "keys": klucze12, "shuffle": True,
                           "shuffle_seed": 2})
    assert [t.key for t in p1.tasks] != [t.key for t in p2.tasks]
    assert p1.spec.spec_id != p2.spec.spec_id
    # Checkpoint => pełny RunSpec zapisany RAZ, obok checkpointu.
    sciezka = str(tmp_path / "checkpoint.json")
    p3 = przygotuj_plan(**{**baza, "checkpoint_path": sciezka})
    assert p3.runspec_path and os.path.exists(p3.runspec_path)
    import json as _json
    assert _json.load(open(p3.runspec_path, encoding="utf-8"))["spec_id"] == p3.spec.spec_id
    with pytest.raises(ValueError, match="Brak zadan"):
        przygotuj_plan(**{**baza, "keys": ["nie-ma-takiego-zadania"]})

