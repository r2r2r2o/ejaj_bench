"""test_2010_wzorzec_rozroznia_loadery_i_limity — wyodrębnione z tests/test_shard10_f0486_yaml_loader.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("yaml-safe-load")


def test_wzorzec_rozroznia_loadery_i_limity():
    sol = (TASK.solution or "").lower()
    assert "safeloader" in sol and "fullloader" in sol
    assert "limit" in sol and "alias" in sol

