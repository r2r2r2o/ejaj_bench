"""test_1964_wzorzec_rozroznia_metody_i_wlasciwosci — wyodrębnione z tests/test_shard10_f0476_method_property.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("ts-u-wariancja-funkcji")


def test_wzorzec_rozroznia_metody_i_wlasciwosci():
    sol = (TASK.solution or "").lower()
    assert "wyłącznie metod" in sol or "tylko metod" in sol or "wyłacznie metod" in sol
    assert "strictfunctiontypes" in sol.replace(" ", "")

