"""test_2023_zalezy_przechodzi — wyodrębnione z tests/test_shard10_f0489_patch_conditional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-idempotencja")


def test_zalezy_przechodzi():
    odp = "GET: tak, POST: nie, PUT: tak, PATCH: zależy od dokumentu, DELETE: tak."
    assert _evaluate(TASK, odp)[0] == 1.0

