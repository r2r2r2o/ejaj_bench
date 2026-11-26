"""test_0541_frozen_crosswalk_agrees_with_original_audit — wyodrębnione z tests/test_executable_replay_crosswalk.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from replay_fixtures import REPLAY_ROWS, identity
import json

def test_frozen_crosswalk_agrees_with_original_audit(audit_artifact):
    crosswalk = json.loads(audit_artifact('powiazanie-wykonywalnych.json').read_bytes())['rows']
    assert crosswalk == REPLAY_ROWS
    replay = json.loads(audit_artifact('replay-zalaczonych.json').read_bytes())['cases']
    skipped = [row for row in replay if row['status'] == 'skipped-executable']
    assert len(skipped) == 63
    assert {identity(row) for row in skipped} == {identity(row) for row in REPLAY_ROWS}

