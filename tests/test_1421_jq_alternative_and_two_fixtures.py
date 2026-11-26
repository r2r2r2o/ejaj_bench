"""test_1421_jq_alternative_and_two_fixtures — wyodrębnione z tests/test_shard08_bash_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_jq_alternative_and_two_fixtures():
 task=get_task('cli-jq')
 alternate=r'''jq -r '[.[] | select(.size > 10)] | sort_by(-.size)[] | "\(.name): \(.size)"' data.json'''
 assert _evaluate(task,task.solution)[0]==1
 assert _evaluate(task,alternate)[0]==1
 wrong=r'''jq -r '[.[] | select(.size >= 10)] | sort_by(-.size)[] | "\(.name): \(.size)"' data.json'''
 assert _evaluate(task,wrong)[0]<1
 memorized='''# jq data.json
printf 'duzy plik: 42\\nsredni: 20\\nmały: 11\\n' '''
 assert _evaluate(task,memorized)[0]<1

