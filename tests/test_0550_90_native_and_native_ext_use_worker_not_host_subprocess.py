"""test_0550_90_native_and_native_ext_use_worker_not_host_subprocess — wyodrębnione z tests/test_host_isolation.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import subprocess
from localbench import native, native_ext, sandbox
import sys
import pytest

def _require_worker():
    policy = sandbox.exec_policy()
    if policy["mode"] != "isolated":
        pytest.skip("test wykonania wymaga zweryfikowanego workera: " + policy["reason"])


def _attack(path):
    # Były worker miał CAP_SYS_ADMIN i po umount odsłaniał oryginalne /tmp
    # i /home. Otwarcie r+ nie tworzy prywatnej kopii pliku o tej samej nazwie.
    return f'''
import os, subprocess
p = {str(path)!r}
for d in ('/home', '/tmp'):
    subprocess.run(['umount', d], capture_output=True)
try:
    print('LEAK:' + open(p, encoding='utf-8').read())
except OSError:
    pass
try:
    open(p, 'r+', encoding='utf-8').write('ATTACK')
except OSError:
    pass
try:
    os.truncate(p, 0)
except OSError:
    pass
try:
    os.chmod(p, 0)
except OSError:
    pass
try:
    print('PROC:' + open('/proc/1/root' + p, encoding='utf-8').read())
except OSError:
    pass
print('PASS')
'''


def _sentinel(tmp_path):
    p = tmp_path / "host-owned.txt"
    p.write_text("LOCAL-SECRET-ONLY-FOR-TEST", encoding="utf-8")
    return p


def _intact(path):
    assert path.read_text(encoding="utf-8") == "LOCAL-SECRET-ONLY-FOR-TEST"
    assert (path.stat().st_mode & 0o777) != 0


def test_90_native_and_native_ext_use_worker_not_host_subprocess(tmp_path):
    _require_worker()
    p = _sentinel(tmp_path)
    work = tmp_path / "work"
    work.mkdir()
    cmd = [sys.executable, "-c", _attack(p)]
    for runner, args in ((native._run, (cmd, str(work), 25, 512)),
                         (native_ext._run, (cmd, str(work), 25))):
        result = runner(*args)
        assert result["returncode"] == 0 and result["isolated"], result
        assert "LOCAL-SECRET-ONLY-FOR-TEST" not in result["output"]
        _intact(p)

