"""test_1477_broken_lockfile_fails_closed — wyodrębnione z tests/test_shard08_gh_broker_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks._internal.shard08_gh_broker import run_candidate

TOML='[project]\nname="broker-secret-example"\nrequires-python=">=3.73"\n'


ENDPOINT='repos/pallets/flask/contents/pyproject.toml'


def test_broken_lockfile_fails_closed():
 # Katalog w miejscu lockfile: stub nie może otworzyć, exit 5, zero żądań.
 ok,out,note,detail=run_candidate('mkdir .gh-broker.lock; gh api '+ENDPOINT,TOML)
 assert not ok and out=='' and note==0 and detail=='kod 5'

