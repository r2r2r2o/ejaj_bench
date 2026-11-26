"""test_1410_aws_literal_quoted_options_are_accepted — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_aws_literal_quoted_options_are_accepted():
    task=get_task('aws-cli-s3')
    code=task.solution.replace('--bucket acme-logs','--bucket "acme-logs"').replace('--prefix 2026/',"--prefix '2026/'").replace('> stare.txt', '> "stare.txt"')
    score,detail=_evaluate(task,code)
    assert score==1,detail

