"""test_2009_wzorzec_pinuje_wersje_i_loader — wyodrębnione z tests/test_shard10_f0486_yaml_loader.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("yaml-safe-load")


def test_wzorzec_pinuje_wersje_i_loader():
    sol = (TASK.solution or "").lower()
    assert "wersji 6" in sol and "typeerror" in sol

