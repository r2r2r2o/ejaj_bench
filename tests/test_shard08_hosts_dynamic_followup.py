"""Dynamiczne hosty i puste wejście; zbiór nadal jest skończony."""
from localbench.quality import _evaluate
from localbench.tasks import get_task


def test_reference_handles_additional_fixtures():
 t=get_task('bash-przetwarzanie');assert _evaluate(t,t.solution)[0]==1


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
