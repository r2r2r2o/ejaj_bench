"""test_1041_replay_identity_is_unique_and_complete — wyodrębnione z tests/test_replay_63_evidence.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from replay_fixtures import REPLAY_ROWS, identity

def test_replay_identity_is_unique_and_complete():
    assert len(REPLAY_ROWS)==len({identity(r) for r in REPLAY_ROWS})==63
