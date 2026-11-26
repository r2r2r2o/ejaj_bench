"""test_0549_90_python_and_rpc_cannot_unmount_and_modify_host_sentinel — wyodrębnione z tests/test_host_isolation.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import subprocess
from localbench import sandbox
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


def test_90_python_and_rpc_cannot_unmount_and_modify_host_sentinel(tmp_path):
    _require_worker()
    p = _sentinel(tmp_path)
    for test_code in (None, "assert x == 1\nprint('PASS')"):
        result = sandbox.run_python_sandboxed(_attack(p) + "\nx=1\n", test_code, timeout_s=25)
        assert result["passed"] and result["isolated"] and result["safe"], result
        assert "LOCAL-SECRET-ONLY-FOR-TEST" not in result["output"]
        _intact(p)

