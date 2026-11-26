"""test_0433_deterministic_cache_keys_do_not_change_values — wyodrębnione z tests/test_audit_replay_0111_0138.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_deterministic_cache_keys_do_not_change_values():
    f=lambda x:x*x
    cache={('12:00',7):f(7),('12:01',7):f(7)}
    assert len(cache)==2 and len(set(cache.values()))==1

