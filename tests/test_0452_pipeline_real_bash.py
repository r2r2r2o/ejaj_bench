"""test_0452_pipeline_real_bash — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
import shutil
import subprocess

@pytest.mark.skipif(not shutil.which('bash'),reason='Bash niedostępny')
def test_pipeline_real_bash():
    script='(exit 7) | (exit 3) | true; echo "$?"; set -o pipefail; (exit 7) | (exit 3) | true; echo "$?"; true | true; echo "$?"'
    p=subprocess.run(['bash','--noprofile','--norc','-c',script],capture_output=True,text=True,check=True,timeout=5)
    assert p.stdout.splitlines()==['0','3','0']

