"""test_0421_epimenides_countermodel — wyodrębnione z tests/test_audit_replay_0041_0073.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_epimenides_countermodel():
    # Jest co najmniej jeden prawdomówny Kreteńczyk; mówiący kłamie.
    cretans={'speaker':False,'other':True}
    all_always_lie=not any(cretans.values())
    assert all_always_lie is False and cretans['speaker'] is False

