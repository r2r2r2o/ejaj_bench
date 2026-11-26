"""test_1422_host_ranking_is_not_a_bag_of_output_substrings — wyodrębnione z tests/test_shard08_bash_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_host_ranking_is_not_a_bag_of_output_substrings():
 task=get_task('bash-przetwarzanie')
 assert _evaluate(task,task.solution)[0]==1
 wrong='''printf 'a 1\\nb 2\\nc 4\\nUNIKALNE: 3\\n' '''
 assert _evaluate(task,wrong)[0]<1
 memorized='''printf 'c 4\\nb 2\\na 1\\nUNIKALNE: 3\\n' '''
 assert _evaluate(task,memorized)[0]<1

