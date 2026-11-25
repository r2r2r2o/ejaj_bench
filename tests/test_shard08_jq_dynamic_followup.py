"""Nowe fixture jq: wielkość niecałkowita, pusta lista i nazwy losowe."""
from localbench.tasks import get_task
from localbench.quality import _evaluate


def test_reference_with_dynamic_and_empty_fixtures():
 t=get_task('cli-jq');assert _evaluate(t,t.solution)[0]==1


def test_integer_only_filter_fails_fractional_size():
 t=get_task('cli-jq')
 bad=t.solution.replace('select(.size > 10)','select(.size > 10 and .size == (.size|floor))')
 assert _evaluate(t,bad)[0]<1


def test_empty_array_is_not_error():
 t=get_task('cli-jq')
 bad=t.solution.replace('jq -r','jq -er')
 assert _evaluate(t,bad)[0]<1
