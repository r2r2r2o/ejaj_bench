"""test_1265_count_reference_newline_filename — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
import pytest
import shutil
import subprocess

@pytest.mark.skipif(not shutil.which('bash') or not shutil.which('find'), reason='brak Bash/find')
def test_count_reference_newline_filename(tmp_path):
    (tmp_path / 'one\ntwo.log').touch()
    (tmp_path / 'ordinary.log').touch()
    command = "find . -maxdepth 1 -name '*.log' -type f -printf x | wc -c"
    assert command in get_task('linux-xargs').solution
    result = subprocess.run(['bash', '-c', command], cwd=tmp_path, capture_output=True, text=True, check=True)
    assert int(result.stdout) == 2

