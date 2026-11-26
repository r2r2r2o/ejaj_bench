"""test_1475_concurrent_mixed_requests_are_paired_by_lock — wyodrębnione z tests/test_shard08_gh_broker_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks._internal.shard08_gh_broker import run_candidate

TOML='[project]\nname="broker-secret-example"\nrequires-python=">=3.73"\n'


ENDPOINT='repos/pallets/flask/contents/pyproject.toml'


def test_concurrent_mixed_requests_are_paired_by_lock():
 # Bez serializacji odpowiedzi zamieniały się (zmierzone 5/20, w tym raz
 # pocięty odczyt). Każde wywołanie stuba dostaje własną odpowiedź.
 script=('gh api '+ENDPOINT+' -H "Accept: application/vnd.github.raw" > get.out 2>/dev/null & p1=$!; '
         'gh api '+ENDPOINT+' -X POST > post.out 2>/dev/null & p2=$!; wait $p1; g=$?; wait $p2; p=$?; '
         'echo "get=$g post=$p"; wc -c < get.out')
 for _ in range(20):
  ok,out,note,_=run_candidate(script,TOML,timeout_s=10)
  lines=out.splitlines()
  assert ok and note==1,(out,note)
  assert lines[0]=='get=0 post=6',out
  assert lines[1].strip()==str(len(TOML)),out

