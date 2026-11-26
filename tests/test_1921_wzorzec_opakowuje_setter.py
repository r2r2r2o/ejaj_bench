"""test_1921_wzorzec_opakowuje_setter — wyodrębnione z tests/test_shard10_f0468_fn_state.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("ts-hooks")


def test_wzorzec_opakowuje_setter():
    assert "setDebounced(() => value)" in (TASK.solution or "")

