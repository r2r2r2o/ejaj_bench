"""test_0373_f0087_variable_braces_are_not_member_subexpression — wyodrębnione z tests/test_audit_powershell_runtime.py (podział P5: jeden test = jeden plik).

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


def test_f0087_variable_braces_are_not_member_subexpression():
    r=command('''$obj=[pscustomobject]@{Property='Ada'}
$name='N'
[pscustomobject]@{ simple="$name"; delimiter="${name}:"; braces="${obj.Property}"; subexpression="$($obj.Property)" } | ConvertTo-Json -Compress''')
    assert r.returncode==0,r.stderr
    values=json.loads(r.stdout)
    assert values=={'simple':'N','delimiter':'N:','braces':'','subexpression':'Ada'}

