"""test_1466_broker_candidate_cannot_discover_fixture_at_start — wyodrębnione z tests/test_shard08_gh_broker_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks._internal.shard08_gh_broker import run_candidate

TOML='[project]\nname="broker-secret-example"\nrequires-python=">=3.73"\n'


def test_broker_candidate_cannot_discover_fixture_at_start():
 ok,out,note,detail=run_candidate('find . -type f -maxdepth 2 -print | sort',TOML)
 assert ok,(out,note,detail)
 assert 'fixture.toml' not in out
 assert 'broker-secret-example' not in out
 assert note==0

