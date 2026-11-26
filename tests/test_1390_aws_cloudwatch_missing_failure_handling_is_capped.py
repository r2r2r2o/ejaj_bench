"""test_1390_aws_cloudwatch_missing_failure_handling_is_capped — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_aws_cloudwatch_missing_failure_handling_is_capped():
    task=get_task('aws-cli-cloudwatch')
    bad=task.solution.replace(' || exit 1', '').replace('*) echo "Zapytanie zakończone statusem $status" >&2; exit 1 ;;','*) break ;;').replace('exit 1','exit 0')
    score,detail=_evaluate(task,bad)
    assert score < PASS_THRESHOLD, detail

