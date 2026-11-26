"""test_1086_0075_0076_azure_upload_aliases_and_reference — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0075_0076_azure_upload_aliases_and_reference():
    task = get_task('azure-blob-upload')
    for options in ('-c mycontainer -n demo.txt -f demo.txt',
                    '--container-name mycontainer --name demo.txt --file demo.txt --content-language pl'):
        answer = f'az storage blob upload --account-name mystorage {options} --auth-mode login\nPo az login używam tokenu Entra i roli Storage Blob Data Contributor.'
        assert _evaluate(task, answer)[0] == 1
    bad = 'az storage blob upload --account-name x --container-name c --name n --file f --source x --auth-mode login'
    assert _evaluate(task, bad)[0] < 1
    assert '--auth-mode login' in task.solution
    assert '--auth-mode login' in task.expect
    assert 'Storage Blob Data Contributor' in task.expect
    assert _evaluate(task, task.expect)[0] == 1

