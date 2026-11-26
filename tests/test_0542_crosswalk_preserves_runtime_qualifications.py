"""test_0542_crosswalk_preserves_runtime_qualifications — wyodrębnione z tests/test_executable_replay_crosswalk.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from replay_fixtures import REPLAY_ROWS

def test_crosswalk_preserves_runtime_qualifications():
    rows=REPLAY_ROWS
    assert all('bez Windows' in x['scope'] for x in rows if x['finding']=='F0144')
    assert all('PGlite' in x['scope'] for x in rows if x['finding'] in {'F0194','F0195','F0196'})
    assert 'wymaga SDK' in next(x for x in rows if x['finding']=='F0010')['scope']

