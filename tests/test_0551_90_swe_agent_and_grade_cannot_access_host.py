"""test_0551_90_swe_agent_and_grade_cannot_access_host — wyodrębnione z tests/test_host_isolation.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
from localbench.mini_repos import MiniRepo
from localbench import mini_swe, sandbox
import os
import pytest
import shlex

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


def test_90_swe_agent_and_grade_cannot_access_host(tmp_path):
    _require_worker()
    p = _sentinel(tmp_path)
    repo = MiniRepo("bezpieczenstwo", "test", {"app.py": "x=1\n"},
                    {"test_app.py": "from app import x\ndef test_x(): assert x==1\n"})
    agent = mini_swe.Sandbox(repo)
    try:
        out = agent.run("python -c " + shlex.quote(_attack(p)))
        assert "exit=0" in out, out
        assert "LOCAL-SECRET-ONLY-FOR-TEST" not in out
        _intact(p)
        # Kopiowanie repo w rodzicu nie może rozwiązać symlinku do hosta.
        os.symlink(p, os.path.join(agent.root, "link-do-hosta"))
        with pytest.raises(ValueError):
            agent.read_file("link-do-hosta")
        result = mini_swe.grade_repo(agent.root, repo, timeout_s=60)
        assert result["passed"] and result["tests_total"] == 1, result
        _intact(p)
    finally:
        agent.cleanup()

