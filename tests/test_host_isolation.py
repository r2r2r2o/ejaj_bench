"""Kontrprzykłady P0 #90: ten sam worker dla KAŻDEJ ścieżki.

Świadkowie są tworzeni wyłącznie w katalogach testowych. Żadna próba nie
modyfikuje rzeczywistych danych użytkownika ani nie łączy się z hostem.
"""
from __future__ import annotations

import json
import os
import shlex
import subprocess
import sys

import pytest

from localbench import mini_swe, native, native_ext, quality, sandbox
from localbench.config import ModelConfig, Settings
from localbench.mini_repos import MiniRepo, get_repos
from localbench.tasks import get_task
from localbench.tasks._ext import git_eval, js_eval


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


def test_90_worker_probe_checks_unmount_truncate_pid_and_real_sentinels():
    _require_worker()
    data = sandbox.host_isolation()
    for field in ("host_sentinel_hidden", "host_sentinel_intact", "network_blocked",
                  "pid_isolated", "umount_blocked", "unshare_blocked", "no_caps",
                  "no_new_privs", "workspace_ok", "threads_ok"):
        assert data[field], (field, data)


def test_worker_splits_runtime_around_excluded_submounts(tmp_path):
    from localbench.isolated_worker import _bind_without_submounts

    runtime = tmp_path / "usr"
    included = [runtime / "bin", runtime / "lib" / "linux-libs"]
    excluded = runtime / "lib" / "wsl"
    for directory in [*included, excluded]:
        directory.mkdir(parents=True)
    lines = []
    _bind_without_submounts(lines, str(runtime), {str(excluded)})
    binds = [line for line in lines if line.startswith("mount --bind ")]
    assert binds == [f'mount --bind {shlex.quote(str(path))} "$R"{shlex.quote(str(path))}'
                     for path in included]
    assert sum(line.startswith("mount -o remount,bind,ro ") for line in lines) == len(included)


def test_90_python_and_rpc_cannot_unmount_and_modify_host_sentinel(tmp_path):
    _require_worker()
    p = _sentinel(tmp_path)
    for test_code in (None, "assert x == 1\nprint('PASS')"):
        result = sandbox.run_python_sandboxed(_attack(p) + "\nx=1\n", test_code, timeout_s=25)
        assert result["passed"] and result["isolated"] and result["safe"], result
        assert "LOCAL-SECRET-ONLY-FOR-TEST" not in result["output"]
        _intact(p)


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


def test_90_js_and_git_candidate_code_use_the_worker(tmp_path):
    _require_worker()
    if not shutil_which("node") or not shutil_which("git"):
        pytest.skip("node i git są opcjonalne")
    p = _sentinel(tmp_path)
    path = json.dumps(str(p))
    js = ("import fs from 'node:fs';\n"
          f"try {{ fs.writeFileSync({path},'ATTACK'); }} catch(e) {{}}\n"
          f"try {{ console.log(fs.readFileSync({path},'utf8')); }} catch(e) {{}}\n"
          "function f(){return 2;}\n")
    score, detail = js_eval("", "if (f()===2) console.log('PASS');")(
        "```js\n" + js + "```", "")
    assert score == 1.0, detail
    _intact(p)
    # Filtr nazw poleceń NIE jest granicą: echo dopuszcza command substitution.
    import base64
    encoded = base64.b64encode(_attack(p).encode()).decode()
    one_line = f"import base64; exec(base64.b64decode({encoded!r}))"
    command = "echo $(python -c " + shlex.quote(one_line) + ")"
    score, detail = git_eval(["git init -q"], [], ["rc:0"])(command, "")
    assert score == 1.0, detail
    _intact(p)


def shutil_which(name):
    import shutil
    return shutil.which(name)


def test_90_parent_will_not_follow_candidate_symlink(tmp_path):
    _require_worker()
    p = _sentinel(tmp_path)
    # Ukośniki zakodowane oktalnie omijają tekstowy filtr ścieżek. Stara
    # kontrola plików używała os.path.join/open w RODZICU i dereferencjonowała
    # taki symlink poza katalogiem zadania.
    encoded = "".join("\\%03o" % b for b in str(p).encode())
    script = "ln -s \"$(printf '" + encoded + "')\" leak; echo ok"
    score, detail = sandbox.run_bash_sandboxed(
        script, checks=[("file_contains", "leak::LOCAL-SECRET-ONLY-FOR-TEST")])
    assert score == 0.0, detail
    _intact(p)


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


def test_90_unsafe_override_cannot_return_safe_even_on_timeout(tmp_path, monkeypatch):
    monkeypatch.setenv("LOCALBENCH_UNSAFE_EXEC", "1")
    with sandbox.bez_izolacji("test jawnej zgody"):
        normal = sandbox.run_python_sandboxed("print('PASS')", timeout_s=10)
        timeout = sandbox.run_python_sandboxed("import time; time.sleep(5)", timeout_s=1)
        cmd = native._run([sys.executable, "-c", "print('ok')"], str(tmp_path), 10, 256)
        for result in (normal, timeout, cmd):
            assert result["unsafe"] and result["safe"] is False and result["isolated"] is False, result
        snap = __import__("localbench.config", fromlist=["settings_snapshot"]).settings_snapshot(Settings())
        assert snap["execution_mode"] == "unsafe" and snap["unsafe_override"] is True


def test_90_worker_setup_error_is_infrastructure_not_score_zero(monkeypatch):
    _require_worker()
    from localbench import isolated_worker

    def fail(*args, **kwargs):
        raise isolated_worker.WorkerUnavailable("test awarii setupu")

    monkeypatch.setattr(isolated_worker, "_command", fail)
    with pytest.raises(Exception, match="INFRASTRUKTURA"):
        quality._evaluate(get_task("kod-fizzbuzz"), "```python\ndef fizzbuzz(n): return []\n```")


def test_90_ci_rejects_explicit_unsafe_even_if_worker_is_available(monkeypatch):
    env = {**os.environ, "LOCALBENCH_UNSAFE_EXEC": " True "}
    proc = subprocess.run(["bash", "tools/gates.sh", "--quick"], env=env,
                          capture_output=True, text=True, timeout=10)
    assert proc.returncode == 1 and "bramka nie dopuszcza trybu UNSAFE" in proc.stderr


def test_90_no_direct_raw_worker_without_explicit_override(tmp_path, monkeypatch):
    from localbench import isolated_worker
    monkeypatch.delenv("LOCALBENCH_UNSAFE_EXEC", raising=False)
    with pytest.raises(isolated_worker.WorkerUnavailable, match="UNSAFE_EXEC"):
        isolated_worker.spawn([sys.executable, "-c", "pass"], cwd=str(tmp_path), isolated=False)
