"""Dynamiczne hosty i puste wejście; zbiór nadal jest skończony."""
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
from tools.validate_tasks import reference_answer


@pytest.mark.parametrize('fenced', [False, True])
def test_reference_handles_additional_fixtures(fenced):
    task = get_task('bash-przetwarzanie')
    assert task is not None
    answer = reference_answer(task) if fenced else task.solution
    assert answer
    score, detail = _evaluate(task, answer)
    assert score == 1, detail


def test_hardcoded_old_two_fixtures_fail():
 t=get_task('bash-przetwarzanie')
 bad='''if grep -q 'host=red' logs/app.log; then
 printf 'red 3\\nblue 2\\nUNIKALNE: 2\\n'
else
 printf 'c 4\\nb 2\\na 1\\nUNIKALNE: 3\\n'
fi'''
 assert _evaluate(t,bad)[0]<1


def test_old_reference_fails_empty_input():
 t=get_task('bash-przetwarzanie')
 bad='''set -euo pipefail
grep -o 'host=[^ ]*' logs/app.log | cut -d= -f2 | sort | uniq -c | sort -rn | awk '{print $2, $1}'
echo "UNIKALNE: $(grep -o 'host=[^ ]*' logs/app.log | cut -d= -f2 | sort -u | wc -l)"'''
 assert _evaluate(t,bad)[0]<1
