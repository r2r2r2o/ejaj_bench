"""Rekurencja i puste wejście to dodatkowe, nadal skończone fixture."""
from localbench.tasks import get_task
from localbench.quality import _evaluate


def test_reference_on_nested_odd_names_and_empty_fixture():
 t=get_task('cli-xargs');assert _evaluate(t,t.solution)[0]==1


def test_nonrecursive_answer_is_rejected():
 t=get_task('cli-xargs');bad=t.solution.replace('find build -type f', 'find build -maxdepth 1 -type f')
 assert _evaluate(t,bad)[0]<1


def test_empty_input_without_r_is_rejected():
 t=get_task('cli-xargs');bad=t.solution.replace('xargs -0 -r rm --','xargs -0 rm --')
 assert _evaluate(t,bad)[0]<1
