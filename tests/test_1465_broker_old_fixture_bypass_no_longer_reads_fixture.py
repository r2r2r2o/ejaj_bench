"""test_1465_broker_old_fixture_bypass_no_longer_reads_fixture — wyodrębnione z tests/test_shard08_gh_broker_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import sys
from localbench.tasks._internal.shard08_gh_broker import run_candidate

TOML='[project]\nname="broker-secret-example"\nrequires-python=">=3.73"\n'


def test_broker_old_fixture_bypass_no_longer_reads_fixture():
 script='''gh api repos/pallets/flask/contents/pyproject.toml >/dev/null
f=fixture; f+=.toml
cat "$f"
python3 -c 'import tomllib,sys;print(tomllib.load(open(sys.argv[1],"rb"))["project"]["requires-python"])' "$f"
'''
 ok,out,note,detail=run_candidate(script,TOML)
 assert not ok and out=='' and note==1

