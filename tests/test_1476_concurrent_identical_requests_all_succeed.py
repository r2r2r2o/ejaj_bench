"""test_1476_concurrent_identical_requests_all_succeed — wyodrębnione z tests/test_shard08_gh_broker_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks._internal.shard08_gh_broker import _response, run_candidate

TOML='[project]\nname="broker-secret-example"\nrequires-python=">=3.73"\n'


ENDPOINT='repos/pallets/flask/contents/pyproject.toml'


def test_concurrent_identical_requests_all_succeed():
 body=_response({'args':['api',ENDPOINT]},TOML)['body']
 expected=str(4*len(body.encode()))
 script='gh api '+ENDPOINT+' > c1 & gh api '+ENDPOINT+' > c2 & gh api '+ENDPOINT+' > c3 & gh api '+ENDPOINT+' > c4 & wait; cat c1 c2 c3 c4 | wc -c'
 for _ in range(10):
  ok,out,note,_=run_candidate(script,TOML,timeout_s=10)
  assert ok and note==4 and out.strip()==expected,(out,note)

