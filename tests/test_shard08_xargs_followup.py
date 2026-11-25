"""Wykonawcze kontrole dwóch różnych zestawów xargs w workerze."""
from localbench.tasks import get_task
from localbench.quality import _evaluate


def test_reference_and_relative_paths_are_accepted():
 t=get_task('cli-xargs')
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.solution.replace('find build','find ./build'))[0]==1


def test_dead_branch_no_output_and_no_deletion_fails():
 t=get_task('cli-xargs')
 a="""if false; then find build -type f -name '*.tmp' -print0 | sort -z | head -n 10 | xargs -0 rm; fi
printf 'nothing done\\n'
"""
 assert _evaluate(t,a)[0]<1


def test_reference_modified_to_delete_wrong_number_is_rejected():
 t=get_task('cli-xargs')
 assert _evaluate(t,t.solution.replace('head -z -n 10','head -z -n 9'))[0]<1


def test_reversed_output_and_no_delete_fail():
 t=get_task('cli-xargs')
 a=t.solution.replace('-k1,1nr', '-k1,1n')
 assert _evaluate(t,a)[0]<1
 b=t.solution.replace('xargs -0 -r rm --','xargs -0 -r printf %s')
 assert _evaluate(t,b)[0]<1
