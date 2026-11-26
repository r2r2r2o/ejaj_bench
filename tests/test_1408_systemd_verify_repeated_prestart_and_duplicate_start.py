"""test_1408_systemd_verify_repeated_prestart_and_duplicate_start — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import subprocess
import pytest

def test_systemd_verify_repeated_prestart_and_duplicate_start(tmp_path):
    import shutil, subprocess
    executable=shutil.which('systemd-analyze')
    if not executable:
        pytest.skip('brak systemd-analyze')
    good=tmp_path/'lb-good.service'
    bad=tmp_path/'lb-bad.service'
    good.write_text('[Service]\nType=simple\nExecStartPre=/bin/true\nExecStartPre=/bin/true\nExecStart=/bin/true\n')
    bad.write_text('[Service]\nType=simple\nExecStart=/bin/true\nExecStart=/bin/true\n')
    p=subprocess.run([executable,'verify',str(good)],capture_output=True,text=True,timeout=15)
    if p.returncode and ('Failed to create' in p.stderr or 'not been booted' in p.stderr):
        pytest.skip('brak sprawnego systemd-analyze w tym środowisku')
    assert p.returncode==0,p.stderr
    p=subprocess.run([executable,'verify',str(bad)],capture_output=True,text=True,timeout=15)
    assert p.returncode!=0 and 'ExecStart' in p.stderr,p.stderr

