"""test_0554_90_forced_refusal_blocks_direct_agent_and_excludes_swe — wyodrębnione z tests/test_host_isolation.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import subprocess
from localbench.config import ModelConfig, Settings
from localbench.mini_repos import get_repos
from localbench.tasks import get_task
from localbench import mini_swe, quality, sandbox
import pytest
import shlex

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


def test_90_forced_refusal_blocks_direct_agent_and_excludes_swe(tmp_path, monkeypatch):
    monkeypatch.delenv("LOCALBENCH_UNSAFE_EXEC", raising=False)
    p = _sentinel(tmp_path)
    repo = get_repos()[0]
    agent = mini_swe.Sandbox(repo)

    class NeverCall:
        def chat(self, *args, **kwargs):
            raise AssertionError("model nie powinien być wywołany bez izolacji")

    try:
        with sandbox.bez_izolacji("test odmowy"):
            out = agent.run("python -c " + shlex.quote(_attack(p)))
            assert "POMINIĘTO: INFRASTRUKTURA" in out
            result = mini_swe.run_swe(NeverCall(), ModelConfig(name="m"), Settings(),
                                      repos=[repo.name])
            assert result["total"] == 0 and result["infra_error_repos"] == [repo.name]
            assert result["repos"][0]["grade"]["blocked"]
            for key in ("kod-fizzbuzz", "linux-bash-real-sum"):
                with pytest.raises(Exception, match="INFRASTRUKTURA"):
                    quality._evaluate(get_task(key), "Nie wiem.")
        _intact(p)
    finally:
        agent.cleanup()

