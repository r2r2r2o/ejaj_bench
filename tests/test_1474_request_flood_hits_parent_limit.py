"""test_1474_request_flood_hits_parent_limit — wyodrębnione z tests/test_shard08_gh_broker_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json
import os
from localbench.tasks._internal.shard08_gh_broker import run_candidate

TOML='[project]\nname="broker-secret-example"\nrequires-python=">=3.73"\n'


ENDPOINT='repos/pallets/flask/contents/pyproject.toml'


def test_request_flood_hits_parent_limit():
 script='python3 -c \'import os,json;a={"args":["api","'+ENDPOINT+'"]};d=(json.dumps(a)+"\\n").encode();[os.write(4,d) for _ in range(100)]\''
 ok,out,note,detail=run_candidate(script,TOML,timeout_s=8)
 assert not ok and out=='' and detail=='limit żądań'

