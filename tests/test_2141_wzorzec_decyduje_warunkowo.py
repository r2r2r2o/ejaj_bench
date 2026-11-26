"""test_2141_wzorzec_decyduje_warunkowo — wyodrębnione z tests/test_shard10_f0516_pbi_choice.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("pbi-podstawy")


def test_wzorzec_decyduje_warunkowo():
    sol = TASK.solution or ""
    assert "wybierz Import" in sol and "pojemność" in sol

