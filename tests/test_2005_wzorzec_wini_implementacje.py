"""test_2005_wzorzec_wini_implementacje — wyodrębnione z tests/test_shard10_f0485_union_branch.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("json-u-liczba-a-lancuch")


def test_wzorzec_wini_implementacje():
    sol = (TASK.solution or "").lower()
    assert "implementacji" in sol and "nie ma prawa" in sol

