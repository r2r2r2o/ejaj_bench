"""test_1553_process_reference_with_mocked_synthetic_processes — wyodrębnione z tests/test_shard08_pwsh_witness_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from pathlib import Path
from localbench.tasks import get_task
import json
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


def test_process_reference_with_mocked_synthetic_processes(tmp_path):
 setup="""function Get-Process {
 foreach ($x in 1,7,2,6,3,5,4) { [pscustomobject]@{Name=\"process-$x\"; WS=($x * 1MB)} }
}\n"""
 cmd=setup+'@('+get_task('pwsh-procesy').solution+') | ConvertTo-Json -Compress'
 p=run(cmd,tmp_path);assert p.returncode==0,p.stderr
 obj=json.loads(p.stdout);assert [x['Name'] for x in obj]==['process-7','process-6','process-5','process-4','process-3']
 assert [x['WS_MiB'] for x in obj]==[7,6,5,4,3]

