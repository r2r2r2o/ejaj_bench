"""test_2024_wzorzec_mowi_o_rfc — wyodrębnione z tests/test_shard10_f0489_patch_conditional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("rest-idempotencja")


def test_wzorzec_mowi_o_rfc():
    assert "5789" in (TASK.solution or "")

