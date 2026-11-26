"""test_1469_broker_returns_raw_only_for_explicit_accept_header — wyodrębnione z tests/test_shard08_gh_broker_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks._internal.shard08_gh_broker import _response
import pytest

TOML='[project]\nname="broker-secret-example"\nrequires-python=">=3.73"\n'


ENDPOINT='repos/pallets/flask/contents/pyproject.toml'


@pytest.mark.parametrize('args,raw',[
 (['api',ENDPOINT,'-H','Accept: application/vnd.github.raw+json'],True),
 (['api',ENDPOINT,'--header','Accept: application/vnd.github.raw'],True),
 (['api',ENDPOINT,'--header=Accept: application/vnd.github.raw+json'],True),
 (['api',ENDPOINT,'-HAccept: application/vnd.github.raw'],True),
 (['api',ENDPOINT],False),
 (['api',ENDPOINT,'--jq','application/vnd.github.raw'],False),
 (['api',ENDPOINT,'-H','Accept: application/json'],False),
])
def test_broker_returns_raw_only_for_explicit_accept_header(args,raw):
 answer=_response({'args':args},TOML)
 assert answer['ok'] is True
 assert (answer['body']==TOML) is raw
 if not raw:assert '"content"' in answer['body']

