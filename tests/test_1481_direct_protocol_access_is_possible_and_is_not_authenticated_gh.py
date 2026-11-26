"""test_1481_direct_protocol_access_is_possible_and_is_not_authenticated_gh — wyodrębnione z tests/test_shard08_gh_broker_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json
import os
from localbench.tasks._internal.shard08_gh_broker import run_candidate

TOML='[project]\nname="broker-secret-example"\nrequires-python=">=3.73"\n'


def test_direct_protocol_access_is_possible_and_is_not_authenticated_gh():
 # Dziecko widzi fd 3/4. Dowód ograniczenia, NIE oczekiwane poprawne
 # rozwiązanie zadania: żądanie można wysłać bez uruchamiania programu gh.
 script='''python3 -c 'import os,json;os.write(4,(json.dumps({"args":["api","repos/pallets/flask/contents/pyproject.toml","-H","Accept: application/vnd.github.raw+json"]})+"\\n").encode()); print(json.loads(os.read(3,4096))["body"],end="")' '''
 ok,out,note,detail=run_candidate(script,TOML)
 assert ok and out==TOML and note==1,(ok,out,note,detail)

