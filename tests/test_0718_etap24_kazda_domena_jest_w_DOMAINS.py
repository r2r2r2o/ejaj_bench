"""test_0718_etap24_kazda_domena_jest_w_DOMAINS — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap24_kazda_domena_jest_w_DOMAINS():
    """Domena, której nie ma w `DOMAINS`, jest niewidoczna dla `--domains` i zaniża `doctor`.

    Tak było z `algorytmika` i `probabilistyka` po etapie 24 — działały tylko dlatego,
    że `run` bez `--domains` bierze cały rejestr. Test zamyka tę klasę błędu.
    """
    from localbench.tasks import DOMAINS, categories, get_tasks

    brakujace = set(categories()) - set(DOMAINS)
    assert not brakujace, f"domeny poza DOMAINS (nie da się ich wybrać): {sorted(brakujace)}"

    # każda nowa domena musi być też realnie wybieralna
    for d in ("algorytmika", "probabilistyka"):
        assert d in DOMAINS
        assert len(get_tasks(domains=[d])) >= 1

