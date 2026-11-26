"""test_1187_0042_upload_valid_flags_quoting_and_permission — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0042_upload_valid_flags_quoting_and_permission():
    task = get_task('gcp-gcloud-upload')
    permission = '\nWymagane storage.objects.create.'
    assert _evaluate(task, 'gcloud storage cp --recursive "lokalny katalog" gs://bucket/prefix/' + permission)[0] == 1
    assert _evaluate(task, 'gcloud storage cp ./plik.txt gs://bucket/ --content-type text/plain' + permission)[0] == 1
    assert _evaluate(task, 'gcloud storage cp --project=projekt plik.txt gs://bucket/' + permission)[0] == 1
    assert _evaluate(task, 'gcloud storage cp plik.txt gs://bucket/\nNie jest potrzebne storage.objects.create.')[0] < 2/3
    assert _evaluate(task, task.solution)[0] == 1

