"""test_1945_wzorzec_wspomina_nouncheckedindexedaccess — wyodrębnione z tests/test_shard10_f0472_runtime_undefined.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("ts-u-generyki")


def test_wzorzec_wspomina_nouncheckedindexedaccess():
    assert "nouncheckedindexedaccess" in (TASK.solution or "").lower().replace(" ", "")

