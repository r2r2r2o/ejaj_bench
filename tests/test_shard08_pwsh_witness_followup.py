"""Tylko własne wzorce w PowerShell 7 pod Linuxem, nie test Windows ani grading.

Zewnętrzny runtime może nie być zainstalowany; takich środowisk nie karzemy.
"""
import json,os,shutil,subprocess
from pathlib import Path
import pytest
from localbench.tasks import get_task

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


def test_files_reference_old_new_hidden_and_nonlog(tmp_path):
 logs=tmp_path/'logs';logs.mkdir()
 for name in ('old.log','.hidden.log','new.log','old.txt'):
  (logs/name).write_text('test')
 import time
 old=time.time()-86400*40
 for name in ('old.log','.hidden.log','old.txt'):os.utime(logs/name,(old,old))
 # Własny tymczasowy PSDrive C: tylko w procesie; to nie system Windows.
 escaped=str(tmp_path).replace("'","''")
 prefix=f"New-PSDrive -Name C -PSProvider FileSystem -Root '{escaped}' | Out-Null\n"
 p=run(prefix+'@('+get_task('pwsh-pliki').solution+') | ConvertTo-Json -Compress',tmp_path)
 assert p.returncode==0,p.stderr
 rows=json.loads(p.stdout);assert sorted(x['Name'] for x in rows)==['.hidden.log','old.log']
 assert all(x['Length']==4 for x in rows)


def test_error_reference_exits_one_and_writes_message(tmp_path):
 p=run(get_task('pwsh-erroraction').solution,tmp_path)
 assert p.returncode==1,(p.stdout,p.stderr)
 assert 'missing.file' in p.stderr
