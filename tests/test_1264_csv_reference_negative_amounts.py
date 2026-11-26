"""test_1264_csv_reference_negative_amounts — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
import pytest
import shutil
import subprocess

@pytest.mark.skipif(not shutil.which('bash') or not shutil.which('awk'), reason='brak Bash/awk')
def test_csv_reference_negative_amounts(tmp_path):
    (tmp_path / 'data.csv').write_text('id,nazwa,kwota\na,A,-9\nb,B,-2\nc,C,-4\n')
    cmd = get_task('linux-bash-real-sum').solution
    result = subprocess.run(['bash', '-c', cmd], cwd=tmp_path, capture_output=True, text=True, check=True)
    assert result.stdout == 'SUMA: -15.00\nMAX: b\n'

