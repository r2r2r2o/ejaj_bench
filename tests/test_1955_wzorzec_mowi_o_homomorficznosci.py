"""test_1955_wzorzec_mowi_o_homomorficznosci — wyodrębnione z tests/test_shard10_f0474_homomorphic.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("ts-u-deep-readonly")


def test_wzorzec_mowi_o_homomorficznosci():
    assert "homomorficz" in (TASK.solution or "").lower()

