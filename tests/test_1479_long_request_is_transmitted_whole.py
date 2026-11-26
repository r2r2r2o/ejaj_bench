"""test_1479_long_request_is_transmitted_whole — wyodrębnione z tests/test_shard08_gh_broker_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks._internal.shard08_gh_broker import _response, run_candidate

TOML='[project]\nname="broker-secret-example"\nrequires-python=">=3.73"\n'


ENDPOINT='repos/pallets/flask/contents/pyproject.toml'


def test_long_request_is_transmitted_whole():
 # ~5,8 KB żądania (powyżej PIPE_BUF): pętla zapisu w stubie.
 body=_response({'args':['api',ENDPOINT]},TOML)['body']
 script='gh api '+ENDPOINT+' '+' '.join(['x'*60]*90)+' | head -c 20'
 ok,out,note,_=run_candidate(script,TOML,timeout_s=10)
 assert ok and note==1 and out==body[:20],(out,note)

