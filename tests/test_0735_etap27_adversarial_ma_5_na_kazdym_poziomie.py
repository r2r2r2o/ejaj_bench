"""test_0735_etap27_adversarial_ma_5_na_kazdym_poziomie — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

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


def test_etap27_adversarial_ma_5_na_kazdym_poziomie():
    from collections import Counter
    from localbench.tasks import level_letter
    ts = _adv()
    licznik = Counter(level_letter(t.level) for t in ts)
    assert licznik == {"B": 5, "E": 5, "M": 5, "H": 5, "V": 5, "U": 5}, dict(licznik)
    assert len(ts) == 30

