"""test_2140_bez_decyzji_nie_przechodzi — wyodrębnione z tests/test_shard10_f0516_pbi_choice.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-podstawy")


NO_CHOICE = ("Import: kopia w modelu, szybko, limit rozmiaru i odświeżanie. "
             "DirectQuery: świeże dane ze źródła, wolniej, obciąża źródło.")


def test_bez_decyzji_nie_przechodzi():
    assert _evaluate(TASK, NO_CHOICE)[0] < 2 / 3

