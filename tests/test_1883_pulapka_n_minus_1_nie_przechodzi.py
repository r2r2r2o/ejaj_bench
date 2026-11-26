"""test_1883_pulapka_n_minus_1_nie_przechodzi — wyodrębnione z tests/test_shard10_f0461_congruence_scope.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("crypto-rsa-pulapka-phi")


def test_pulapka_n_minus_1_nie_przechodzi():
    assert _evaluate(TASK, "phi = 142, d = 103")[0] < 2 / 3

