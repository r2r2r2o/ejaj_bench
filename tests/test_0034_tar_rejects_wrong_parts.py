"""test_0034_tar_rejects_wrong_parts — wyodrębnione z tests/test_audit_curl_tar.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('answer',[
 'tar -czf logs.tar.gz other\ntar -xzf logs.tar.gz',
 'tar -czf logs.tar.gz logs\ntar -xzf other.tar.gz',
 'tar -cf logs.tar.gz logs\ntar -xf logs.tar.gz',
])
def test_tar_rejects_wrong_parts(answer):
 assert _evaluate(get_task('tool-tar-archiwum'),answer)[0]==0

