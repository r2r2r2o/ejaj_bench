"""test_1472_broker_times_out_blocked_script — wyodrębnione z tests/test_shard08_gh_broker_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks._internal.shard08_gh_broker import run_candidate

TOML='[project]\nname="broker-secret-example"\nrequires-python=">=3.73"\n'


def test_broker_times_out_blocked_script():
 ok,out,note,detail=run_candidate('read -r ignored; while :; do :; done',TOML,timeout_s=1)
 assert not ok and detail=='timeout'

