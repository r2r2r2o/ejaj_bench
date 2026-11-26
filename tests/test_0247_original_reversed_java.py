"""test_0247_original_reversed_java — wyodrębnione z tests/test_audit_java_reference.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from pathlib import Path
from localbench.native import check_stdout
from localbench.tasks import get_task
import pytest
import shutil
import subprocess

@pytest.mark.skipif(not shutil.which('javac') or not shutil.which('java'),reason='brak JDK')
def test_original_reversed_java(tmp_path):
    source=(Path(__file__).parent/'f0115_original.java.txt').read_text()
    (tmp_path/'Main.java').write_text(source)
    subprocess.run(['javac','Main.java'],cwd=tmp_path,check=True,capture_output=True,timeout=15)
    p=subprocess.run(['java','-cp',str(tmp_path),'Main'],cwd=tmp_path,check=True,capture_output=True,text=True,timeout=10)
    assert p.stdout.splitlines()==['b=1','a=2']
    task=get_task('java-hashmap-czestosc')
    assert check_stdout({'passed':True,'returncode':p.returncode,'output':p.stdout},task.expected_stdout,unordered=task.stdout_unordered)[0]

