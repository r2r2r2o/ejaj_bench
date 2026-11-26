"""test_2008_stary_bez_wersji_i_limitow_nie_przechodzi — wyodrębnione z tests/test_shard10_f0486_yaml_loader.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("yaml-safe-load")


STARY = "yaml.load może tworzyć obiekty Pythona; safe_load = tylko typy; billion laughs = rozwinięcie aliasów"


def test_stary_bez_wersji_i_limitow_nie_przechodzi():
    assert _evaluate(TASK, STARY)[0] < 2 / 3

