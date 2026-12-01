"""test_0540_executable_replay_records_have_key_label_and_exact_payload_in_fixtures — wyodrębnione z tests/test_executable_replay_crosswalk.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from replay_fixtures import REPLAY_ROWS, ROOT, exact_payload, replay_fixture_path

def test_executable_replay_records_have_key_label_and_exact_payload_in_fixtures():
    assert len(REPLAY_ROWS) == 63
    assert all(x['fixtures'] and x['test'] for x in REPLAY_ROWS)
    for x in REPLAY_ROWS:
        for fixture in x['fixtures']:
            assert not (ROOT / fixture).exists(), 'Replay nie może wymagać kopii pod starą ścieżką'
            assert replay_fixture_path(fixture).is_file()
        assert exact_payload(x)
        filename,func=x['test'].split('::')
        assert (ROOT/filename).is_file()
        assert 'def '+func+'(' in (ROOT/filename).read_text(encoding='utf-8')

