"""test_1162_0042_gcp_iam_role_and_scope_same_command — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0042_gcp_iam_role_and_scope_same_command():
    task = get_task('gcp-iam-role')
    cmd = 'gcloud storage buckets add-iam-policy-binding gs://bucket --member=user:x@y --role=roles/storage.objectViewer'
    assert _evaluate(task, cmd)[0] == 1
    assert _evaluate(task, 'gcloud storage buckets add-iam-policy-binding gs://bucket --member user:x@y --role roles/storage.objectViewer')[0] == 1
    assert _evaluate(task, cmd.replace('roles/storage.objectViewer', 'roles/storage.admin') + '; role alternatywna: roles/storage.objectViewer')[0] == 0
    assert _evaluate(task, cmd.replace('--role=roles/storage.objectViewer', '--role=roles/storage.admin') + '\n--role=roles/storage.objectViewer')[0] == 0
    assert _evaluate(task, cmd.replace('gs://bucket', 'gs://bucket/object'))[0] == 0
    assert _evaluate(task, cmd.replace('user:x@y', 'allUsers'))[0] == 0

