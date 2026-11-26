"""test_1224_0170_parallel_push_depends_on_target_and_ancestry — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0170_parallel_push_depends_on_target_and_ancestry():
    task = get_task('git-v-praca-rownolegla')
    answer = ('Jeśli wypychają własne gałęzie, oba push mogą się udać; ten sam plik nie '
              'wywołuje konfliktu podczas push. Przy rozbieżnych commitach do tej samej '
              'zdalnej gałęzi drugi push zostanie odrzucony; trzeba fetch oraz merge/rebase '
              'i rozwiązać ewentualne konflikty. Pomagają częste małe zmiany i komunikacja.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert 'osobne gałęzie' in task.solution and 'ewentualny konflikt' in task.solution

