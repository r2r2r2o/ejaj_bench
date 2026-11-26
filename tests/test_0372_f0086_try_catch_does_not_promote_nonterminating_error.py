"""test_0372_f0086_try_catch_does_not_promote_nonterminating_error — wyodrębnione z tests/test_audit_powershell_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
import os
import shutil
import subprocess

PWSH=os.environ.get('PWSH') or shutil.which('pwsh')


pytestmark=pytest.mark.skipif(not PWSH,reason='brak opcjonalnego pwsh')


def command(code,mode='-Command'):
    return subprocess.run([PWSH,'-NoLogo','-NoProfile','-NonInteractive',mode,code],
                          text=True,capture_output=True,timeout=30)


def test_f0086_try_catch_does_not_promote_nonterminating_error():
    r=command("try { Write-Error 'oops'; 'continued' } catch { 'caught' }; 'end'")
    assert r.returncode==0
    assert r.stdout.splitlines()==['continued','end']
    assert 'oops' in r.stderr
    promoted=command("try { Write-Error 'oops' -ErrorAction Stop; 'continued' } catch { 'caught' }; 'end'")
    assert promoted.returncode==0
    assert promoted.stdout.splitlines()==['caught','end']
    rethrow=command("try { Write-Error 'oops' -ErrorAction Stop } catch { throw }")
    assert rethrow.returncode!=0

