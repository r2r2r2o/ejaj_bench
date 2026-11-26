"""test_1992_wzorzec_zaprzecza_nfc — wyodrębnione z tests/test_shard10_f0482_jcs_unicode.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("json-v-jcs-kanoniczny")


def test_wzorzec_zaprzecza_nfc():
    assert "nie stosuje normalizacji nfc" in (TASK.solution or "").lower()

