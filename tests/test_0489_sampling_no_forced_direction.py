"""test_0489_sampling_no_forced_direction — wyodrębnione z tests/test_audit_replay_0257_0261.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_sampling_no_forced_direction():
    sample=[4]*6;night=[4]*18
    assert sum(sample)/len(sample)==sum(sample+night)/len(sample+night)

