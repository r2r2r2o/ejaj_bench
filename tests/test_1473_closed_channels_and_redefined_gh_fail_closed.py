"""test_1473_closed_channels_and_redefined_gh_fail_closed — wyodrębnione z tests/test_shard08_gh_broker_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks._internal.shard08_gh_broker import run_candidate

TOML='[project]\nname="broker-secret-example"\nrequires-python=">=3.73"\n'


ENDPOINT='repos/pallets/flask/contents/pyproject.toml'


def test_closed_channels_and_redefined_gh_fail_closed():
 ok,_,note,_=run_candidate('exec 3>&- 4>&-; gh api '+ENDPOINT,TOML)
 assert not ok and note==0
 ok,out,note,_=run_candidate('gh() { :; }; gh api '+ENDPOINT+'; echo hi',TOML)
 assert ok and note==0 and out=='hi\n'

