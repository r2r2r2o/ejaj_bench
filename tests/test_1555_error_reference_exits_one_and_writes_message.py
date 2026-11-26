"""test_1555_error_reference_exits_one_and_writes_message — wyodrębnione z tests/test_shard08_pwsh_witness_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from pathlib import Path
from localbench.tasks import get_task
import pytest
import shutil
import os
import subprocess

PWSH=shutil.which('pwsh') or '/home/user/.cache/pwsh-local/unpacked/pwsh'


pytestmark=pytest.mark.skipif(not Path(PWSH).is_file(),reason='brak lokalnego PowerShell')


def run(script,cwd):
 p=subprocess.run([PWSH,'-NoLogo','-NoProfile','-NonInteractive','-Command',script],cwd=cwd,
                  capture_output=True,text=True,timeout=30,env={**os.environ,'NO_COLOR':'1'})
 return p


def test_error_reference_exits_one_and_writes_message(tmp_path):
 p=run(get_task('pwsh-erroraction').solution,tmp_path)
 assert p.returncode==1,(p.stdout,p.stderr)
 assert 'missing.file' in p.stderr

