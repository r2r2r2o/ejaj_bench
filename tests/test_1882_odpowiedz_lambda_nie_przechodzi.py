"""test_1882_odpowiedz_lambda_nie_przechodzi — wyodrębnione z tests/test_shard10_f0461_congruence_scope.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("crypto-rsa-pulapka-phi")


def test_odpowiedz_lambda_nie_przechodzi():
    assert _evaluate(TASK, "phi = 120, d = 43")[0] < 2 / 3

