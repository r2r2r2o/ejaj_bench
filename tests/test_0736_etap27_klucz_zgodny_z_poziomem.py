"""test_0736_etap27_klucz_zgodny_z_poziomem — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys
from localbench.tasks import get_tasks

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _adv():
    from localbench.tasks import get_tasks
    return get_tasks(domains=["adversarial"])


def test_etap27_klucz_zgodny_z_poziomem():
    from localbench.tasks import level_letter
    zle = [t.key for t in _adv() if t.key.split("-")[1].upper() != level_letter(t.level)]
    assert not zle, zle

