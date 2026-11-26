"""test_0371_bounded_polynomial_proof — wyodrębnione z tests/test_audit_polynomial_unit.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from pathlib import Path
import pytest
import shutil
import subprocess

def test_bounded_polynomial_proof():
    if not shutil.which('node'):
        pytest.skip('Node not installed')
    script=Path(__file__).with_name('test_audit_polynomial_unit.mjs')
    result=subprocess.run(['node',str(script)],capture_output=True,text=True,timeout=20)
    assert result.returncode==0, result.stderr
    assert 'bounded counterexample checks passed' in result.stdout

