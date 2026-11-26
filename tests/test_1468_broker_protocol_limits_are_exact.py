"""test_1468_broker_protocol_limits_are_exact — wyodrębnione z tests/test_shard08_gh_broker_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks._internal.shard08_gh_broker import _response

TOML='[project]\nname="broker-secret-example"\nrequires-python=">=3.73"\n'


ENDPOINT='repos/pallets/flask/contents/pyproject.toml'


def test_broker_protocol_limits_are_exact():
 assert _response({'args':['api',ENDPOINT,'x'*4096]},TOML)['ok'] is True
 assert _response({'args':['api',ENDPOINT,'x'*4097]},TOML)['ok'] is False
 assert _response({'args':['api',ENDPOINT]+['z']*98},TOML)['ok'] is True
 assert _response({'args':['api',ENDPOINT]+['z']*99},TOML)['ok'] is False

