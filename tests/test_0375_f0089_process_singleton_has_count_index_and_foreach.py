"""test_0375_f0089_process_singleton_has_count_index_and_foreach — wyodrębnione z tests/test_audit_powershell_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json
import pytest
import os
import shutil
import subprocess

PWSH=os.environ.get('PWSH') or shutil.which('pwsh')


pytestmark=pytest.mark.skipif(not PWSH,reason='brak opcjonalnego pwsh')


def command(code,mode='-Command'):
    return subprocess.run([PWSH,'-NoLogo','-NoProfile','-NonInteractive',mode,code],
                          text=True,capture_output=True,timeout=30)


def test_f0089_process_singleton_has_count_index_and_foreach():
    r=command('''$x = Get-Process -Id $PID
[pscustomobject]@{ scalarNotArray= -not ($x -is [array]); count=$x.Count; indexId=$x[0].Id; foreachId=$x.ForEach({$_.Id}); expected=$PID; wrappedArray=(@($x) -is [array]) } | ConvertTo-Json -Compress''')
    assert r.returncode==0,r.stderr
    val=json.loads(r.stdout)
    assert val['scalarNotArray'] and val['wrappedArray'] and val['count']==1
    assert val['indexId']==val['expected']
    assert val['foreachId']==[val['expected']]  # ForEach zwraca kolekcję

