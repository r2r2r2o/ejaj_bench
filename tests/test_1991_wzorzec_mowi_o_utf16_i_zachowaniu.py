"""test_1991_wzorzec_mowi_o_utf16_i_zachowaniu — wyodrębnione z tests/test_shard10_f0482_jcs_unicode.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("json-v-jcs-kanoniczny")


def test_wzorzec_mowi_o_utf16_i_zachowaniu():
    sol = (TASK.solution or "").lower()
    assert "utf-16" in sol and "zachowane" in sol

