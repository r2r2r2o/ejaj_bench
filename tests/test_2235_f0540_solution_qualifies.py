"""test_2235_f0540_solution_qualifies — wyodrębnione z tests/test_shard10_f0540_opt_in.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("wcf-h-serializacja-typy")


def test_f0540_solution_qualifies():
    assert "OPT-IN" in (TASK.solution or "").upper().replace("OPTIN", "OPT-IN")

