"""test_1416_xargs_reference_safe_for_newlines_and_extensions — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import re
import subprocess
from localbench.tasks import get_task
import pytest

def test_xargs_reference_safe_for_newlines_and_extensions(tmp_path):
    import re,shutil,subprocess
    if not all(shutil.which(name) for name in ('bash','find','rm','wc')):
        pytest.skip('brak narzędzi Bash/find/rm/wc')
    for name in ('one\ntwo.txt','sp ace.txt','other.log','one\ntwo.log','keep.csv'):
        (tmp_path/name).write_text('fixture')
    task=get_task('linux-xargs')
    commands=re.findall(r'`([^`]+)`',task.solution)
    delete, count=commands[-2:]
    p=subprocess.run(['bash','-c',count],cwd=tmp_path,capture_output=True,text=True,timeout=10,check=True)
    assert p.stdout.strip()=='2'
    subprocess.run(['bash','-c',delete],cwd=tmp_path,capture_output=True,text=True,timeout=10,check=True)
    assert sorted(p.name for p in tmp_path.iterdir())==['keep.csv','one\ntwo.log','other.log']

