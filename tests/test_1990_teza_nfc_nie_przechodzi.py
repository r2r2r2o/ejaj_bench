"""test_1990_teza_nfc_nie_przechodzi — wyodrębnione z tests/test_shard10_f0482_jcs_unicode.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-v-jcs-kanoniczny")


def test_teza_nfc_nie_przechodzi():
    odp = ("Skrót zależy od bajtów. Trzeba narzucić sortowanie leksykograficzne kluczy, "
           "minifikację bez białych znaków i spacji, jednolitą reprezentację liczb "
           "(1.0, eksponent) oraz unicode z escapowaniem — JCS stosuje normalizację NFC. "
           "Tak stanowi RFC 8785 (kanoniczna postać, canonicalizacja).")
    assert _evaluate(TASK, odp)[0] < 2 / 3

