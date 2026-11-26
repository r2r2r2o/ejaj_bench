"""test_1413_s3_explicit_stdout_fd_is_accepted — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_s3_explicit_stdout_fd_is_accepted():
    task=get_task('aws-cli-s3')
    score,detail=_evaluate(task,task.solution.replace('> stare.txt','1> stare.txt'))
    assert score==1,detail

