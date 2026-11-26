"""test_1554_files_reference_old_new_hidden_and_nonlog — wyodrębnione z tests/test_shard08_pwsh_witness_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import time
from pathlib import Path
from localbench.tasks import get_task
import json
import os
import pytest
import shutil
import subprocess

PWSH=shutil.which('pwsh') or '/home/user/.cache/pwsh-local/unpacked/pwsh'


pytestmark=pytest.mark.skipif(not Path(PWSH).is_file(),reason='brak lokalnego PowerShell')


def run(script,cwd):
 p=subprocess.run([PWSH,'-NoLogo','-NoProfile','-NonInteractive','-Command',script],cwd=cwd,
                  capture_output=True,text=True,timeout=30,env={**os.environ,'NO_COLOR':'1'})
 return p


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

