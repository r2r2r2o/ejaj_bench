"""test_1266_ip_reference_output_shape — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
import pytest
import shutil
import subprocess

@pytest.mark.skipif(not shutil.which('bash') or not shutil.which('awk'), reason='brak Bash/awk')
def test_ip_reference_output_shape(tmp_path):
    (tmp_path / 'access.log').write_text('1.2.3.4 a\n1.2.3.4 b\n5.6.7.8 c\n')
    cmd = get_task('linux-potok').solution
    out = subprocess.run(['bash', '-c', cmd], cwd=tmp_path, capture_output=True, text=True, check=True).stdout
    assert out == '1.2.3.4 2\n5.6.7.8 1\n'

