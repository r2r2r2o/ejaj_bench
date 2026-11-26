"""test_1478_garbage_before_gh_poisons_reply_queue_in_order — wyodrębnione z tests/test_shard08_gh_broker_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks._internal.shard08_gh_broker import run_candidate

TOML='[project]\nname="broker-secret-example"\nrequires-python=">=3.73"\n'


ENDPOINT='repos/pallets/flask/contents/pyproject.toml'


def test_garbage_before_gh_poisons_reply_queue_in_order():
 # Niezmiennik: każda linia żądania dostaje dokładnie jedną odpowiedź,
 # w kolejności. Śmieci kandydata zatruwają kolejkę jemu samemu.
 script='echo zzz >&4; echo zzz >&4; gh api '+ENDPOINT+'; echo "gh_exit=$?"'
 ok,out,note,_=run_candidate(script,TOML,timeout_s=10)
 assert ok and note==1 and out=='gh_exit=6\n',(out,note)

