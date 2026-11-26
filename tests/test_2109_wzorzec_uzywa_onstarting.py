"""test_2109_wzorzec_uzywa_onstarting — wyodrębnione z tests/test_shard10_f0508_middleware_onstarting.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("asp-middleware")


def test_wzorzec_uzywa_onstarting():
    assert "OnStarting" in (TASK.solution or "")

