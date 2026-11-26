"""test_1467_broker_validates_method_and_endpoint_in_parent — wyodrębnione z tests/test_shard08_gh_broker_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks._internal.shard08_gh_broker import _response
import pytest

TOML='[project]\nname="broker-secret-example"\nrequires-python=">=3.73"\n'


ENDPOINT='repos/pallets/flask/contents/pyproject.toml'


@pytest.mark.parametrize('args,ok',[
 (['api',ENDPOINT],True),
 (['api',ENDPOINT,'-f','ref=main'],False),
 (['api',ENDPOINT,'-X','GET','-f','ref=main'],True),
 (['api',ENDPOINT,'-X','get','-f','ref=main'],True),
 (['api',ENDPOINT,'-XGET'],True),
 (['api',ENDPOINT,'-XPOST'],False),
 (['api',ENDPOINT,'--method=GET'],True),
 (['api',ENDPOINT,'--method='],False),
 (['api',ENDPOINT,'-X'],False),
 (['api',ENDPOINT,'--method'],False),
 (['api',ENDPOINT+'.bak'],False),
 (['api',ENDPOINT,'-X','POST'],False),
 (['api',ENDPOINT,ENDPOINT],False),
 (['api',ENDPOINT+'?ref=branch'],True),
 (['api','/'+ENDPOINT],True),
 (['api',ENDPOINT+'/'],True),
 (['api',ENDPOINT,'-X','POST','-X','GET'],True),
 (['api',ENDPOINT,'--method','GET','--method','POST'],False),
 (['api',ENDPOINT,'-X','get '],False),
 (['api',ENDPOINT,'-fref=main'],False),
])
def test_broker_validates_method_and_endpoint_in_parent(args,ok):
 answer=_response({'args':args},TOML)
 assert answer['ok'] is ok
 if ok:assert 'body' in answer
 else:assert 'body' not in answer

