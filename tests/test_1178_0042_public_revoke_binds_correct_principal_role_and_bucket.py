"""test_1178_0042_public_revoke_binds_correct_principal_role_and_bucket — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0042_public_revoke_binds_correct_principal_role_and_bucket():
    task = get_task('gcp-pulapka-publiczny-bucket')
    prefix = 'Publiczny odczyt: allUsers i roles/storage.objectViewer. '
    cmd = 'gcloud storage buckets remove-iam-policy-binding gs://b --member=allUsers --role=roles/storage.objectViewer'
    assert _evaluate(task, prefix + cmd)[0] == 1
    assert _evaluate(task, prefix + cmd.replace('--member=allUsers', '--member allUsers').replace('--role=roles/storage.objectViewer', '--role roles/storage.objectViewer'))[0] == 1
    assert _evaluate(task, prefix + cmd.replace('--member=allUsers', '--member=user:x@y'))[0] < 2/3
    assert _evaluate(task, prefix + cmd.replace('--role=roles/storage.objectViewer', '--role=roles/storage.admin'))[0] < 2/3
    assert _evaluate(task, prefix + cmd.replace('gs://b', 'gs://b/object'))[0] < 2/3
    assert _evaluate(task, prefix + cmd + ' --member=user:x@y')[0] < 2/3
    assert _evaluate(task, prefix + 'Usuń wiązanie roli dla allUsers na buckecie.')[0] == 1
    assert _evaluate(task, prefix + 'Nie usuwaj dostępu i nie cofnij wiązania.')[0] < 2/3
    assert _evaluate(task, task.solution)[0] == 1

