"""test_1186_0042_upload_requires_local_source_and_bucket_destination — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('command', [
    'gcloud storage cp gs://bucket/plik.txt ./plik.txt',
    'gcloud storage cp gs://bucket/plik.txt gs://inne/plik.txt',
    'gcloud storage cp gs://bucket/plik.txt',
    'gcloud storage cp --content-type=gs://bucket plik.txt ./plik.txt',
    'gcloud storage cp plik.txt ./plik.txt; echo gs://bucket/',
])
def test_0042_upload_requires_local_source_and_bucket_destination(command):
    task = get_task('gcp-gcloud-upload')
    assert _evaluate(task, command + '\nWymagane storage.objects.create.')[0] < 2/3

