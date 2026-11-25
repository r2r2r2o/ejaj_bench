"""Small JS proof helper verified independently of PGlite installation."""
import shutil
import subprocess
from pathlib import Path
import pytest


def test_bounded_polynomial_proof():
    if not shutil.which('node'):
        pytest.skip('Node not installed')
    script=Path(__file__).with_name('test_f0195_polynomial_unit.mjs')
    result=subprocess.run(['node',str(script)],capture_output=True,text=True,timeout=20)
    assert result.returncode==0, result.stderr
    assert 'bounded counterexample checks passed' in result.stdout
