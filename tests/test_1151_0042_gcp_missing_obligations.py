"""test_1151_0042_gcp_missing_obligations — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,bad', [
    ('gcp-gcloud-upload', 'gcloud storage cp plik.txt gs://bucket/'),
    ('gcp-iam-role', 'gcloud projects add-iam-policy-binding projekt --member=user:x@y --role=roles/storage.objectViewer'),
    ('gcp-pulapka-publiczny-bucket', 'Publiczny dostęp zapewnia allUsers z rolą roles/storage.objectViewer.'),
    ('gcp-u-sa-impersonacja', 'W łańcuchu wygeneruj token przez roles/iam.serviceAccountTokenCreator i użyj go w aplikacji. Zysk: nie ma klucza do rotacji.'),
])
def test_0042_gcp_missing_obligations(key, bad):
    task = get_task(key)
    assert _evaluate(task, bad)[0] < 2/3
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

