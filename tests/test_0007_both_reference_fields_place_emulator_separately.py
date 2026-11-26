"""test_0007_both_reference_fields_place_emulator_separately — wyodrębnione z tests/test_audit_android_sdk_static.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

def test_both_reference_fields_place_emulator_separately():
    t=get_task('androidsdk-struktura')
    assert 'Emulator ma osobny katalog emulator/' in t.expect
    assert 'sdkmanager, avdmanager, emulator' not in t.expect

