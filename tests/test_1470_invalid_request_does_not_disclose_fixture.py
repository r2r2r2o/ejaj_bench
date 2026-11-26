"""test_1470_invalid_request_does_not_disclose_fixture — wyodrębnione z tests/test_shard08_gh_broker_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks._internal.shard08_gh_broker import _response
import pytest

TOML='[project]\nname="broker-secret-example"\nrequires-python=">=3.73"\n'


ENDPOINT='repos/pallets/flask/contents/pyproject.toml'


@pytest.mark.parametrize('bad_request',[None,[],{}, {'args':'oops'}, {'args':['api',1]}, {'args':['api',ENDPOINT],'other':1}, {'args':['x'*5000]}])
def test_invalid_request_does_not_disclose_fixture(bad_request):
 assert _response(bad_request,TOML)=={'ok':False}

