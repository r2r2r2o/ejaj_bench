"""test_2113_wzorzec_ma_param_i_minimum — wyodrębnione z tests/test_shard10_f0509_validation_param.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("asp-validation")


def test_wzorzec_ma_param_i_minimum():
    sol = TASK.solution or ""
    assert "[param:" in sol and "MinimumLength = 2" in sol

