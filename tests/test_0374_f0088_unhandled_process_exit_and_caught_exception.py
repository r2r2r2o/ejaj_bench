"""test_0374_f0088_unhandled_process_exit_and_caught_exception — wyodrębnione z tests/test_audit_powershell_runtime.py (podział P5: jeden test = jeden plik).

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


def test_f0088_unhandled_process_exit_and_caught_exception(tmp_path):
    cmd=command("throw 'oops'")
    assert cmd.returncode!=0 and 'oops' in cmd.stderr
    script=tmp_path/'failure.ps1';script.write_text("throw 'oops'\n")
    by_file=command(str(script),mode='-File')
    assert by_file.returncode!=0 and 'oops' in by_file.stderr
    caught=command("try { throw 'oops' } catch { 'handled' }")
    assert caught.returncode==0 and caught.stdout.strip()=='handled'
    explicit=command("try { throw 'oops' } catch { exit 7 }")
    assert explicit.returncode==7

