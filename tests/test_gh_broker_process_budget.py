"""Offline broker: process budget and error reporting under parallel load."""
import subprocess
from pathlib import Path

import pytest

from localbench import sandbox
from localbench.infra import GradingInfrastructure
from localbench.isolated_worker import WorkerUnavailable
from localbench.tasks._internal import shard08_gh_broker as broker
from localbench.tasks._internal import shard08_gh_file as grader

_TOML = '[project]\nrequires-python=">=3.73"\n'
_ENDPOINT = 'repos/pallets/flask/contents/pyproject.toml'


@pytest.fixture
def isolated_worker():
    policy = sandbox.exec_policy()
    if policy['mode'] != 'isolated':
        pytest.skip(policy['reason'])


def test_broker_reuses_shell_and_stub_processes(isolated_worker, monkeypatch):
    spawn = broker.worker_spawn
    trace = 'import os\nwith open("stub.pid", "w") as marker: marker.write(str(os.getpid()))\n'
    # Read the actual jq PID from /proc without executing a workspace file.
    command = r'''['jq','-Rsr','--rawfile','stat','/proc/self/stat',
                   '($stat | split(" ")[0]), (split("\\n")[0])']'''
    stub = broker.STUB.replace("['jq','-r',expr]", command, 1)
    assert stub != broker.STUB
    monkeypatch.setattr(broker, 'STUB', trace + stub)

    def trace_launch(command, *, cwd, **kwargs):
        observe = 'printf "%s\\n" "$$" > launcher.pid; '
        return spawn([*command[:-1], observe + command[-1]], cwd=cwd, **kwargs)

    monkeypatch.setattr(broker, 'worker_spawn', trace_launch)
    script = f'''IFS= read -r launcher < launcher.pid
printf '%s %s\n' "$launcher" "$$"
gh api {_ENDPOINT} -H 'Accept: application/vnd.github.raw+json' --jq .
IFS= read -r stub < stub.pid || test -n "$stub"
printf '%s\n' "$stub"
'''
    ok, output, requests, detail = broker.run_candidate(script, _TOML)
    assert ok and requests == 1, (output, requests, detail)
    shell_pids, jq_pid, input_line, stub_pid = output.splitlines()
    assert input_line == '[project]'
    assert (shell_pids.split()[1], jq_pid) == (shell_pids.split()[0], stub_pid)


def test_broker_excludes_candidate_stderr_from_grade(isolated_worker):
    ok, out, requests, detail = broker.run_candidate(
        'printf "candidate-generated diagnostic\\n%131072sEND" x >&2; exit 254', _TOML,
    )
    assert (ok, out, requests) == (False, '', 0)
    assert detail == 'kod 254'


def test_broker_filter_handles_closed_candidate_stdin(isolated_worker, monkeypatch):
    # Some launchers fill closed standard descriptors. Close it in the shim
    # too, so the temporary file can actually be assigned descriptor zero.
    original = broker.STUB
    hook = 'try: os.close(0)\nexcept OSError: pass\n'
    monkeypatch.setattr(broker, 'STUB', original.replace('if expr is not None:', hook + 'if expr is not None:', 1))
    script = f"gh api {_ENDPOINT} --jq '.content | @base64d' 0<&-"
    ok, output, requests, detail = broker.run_candidate(script, _TOML)
    assert (ok, output, requests) == (True, _TOML + '\n', 1), detail


def test_broker_keeps_gh_when_script_resets_path(isolated_worker):
    script = f"export PATH=/usr/bin:/bin\ngh api {_ENDPOINT} -H 'Accept: application/vnd.github.raw+json'"
    ok, output, requests, detail = broker.run_candidate(script, _TOML)
    assert (ok, output, requests) == (True, _TOML, 1), detail


def test_broker_filter_preserves_contents_line_endings(isolated_worker):
    fixture = _TOML.replace('\n', '\r\n')
    script = f"gh api {_ENDPOINT} --jq '.content | @base64d'"
    ok, output, requests, detail = broker.run_candidate(script, fixture)
    assert (ok, output, requests) == (True, fixture + '\n', 1), detail


def test_broker_does_not_execute_workspace_files_directly(isolated_worker, monkeypatch):
    spawn = broker.worker_spawn

    def remove_execute_bits(command, *, cwd, **kwargs):
        for path in Path(cwd).rglob('*'):
            if path.is_file():
                path.chmod(0o600)
        return spawn(command, cwd=cwd, **kwargs)

    monkeypatch.setattr(broker, 'worker_spawn', remove_execute_bits)
    script = f"gh api {_ENDPOINT} -H 'Accept: application/vnd.github.raw+json'"
    ok, output, requests, detail = broker.run_candidate(script, _TOML)
    assert (ok, output, requests) == (True, _TOML, 1), detail


def test_broker_worker_start_failure_is_infrastructure(monkeypatch):
    monkeypatch.setattr(broker, 'require_host_isolation', lambda: None)

    def unavailable(*args, stderr, **kwargs):
        assert stderr == subprocess.DEVNULL
        raise WorkerUnavailable('test: nie udało się utworzyć procesu')

    monkeypatch.setattr(broker, 'worker_spawn', unavailable)
    with pytest.raises(GradingInfrastructure, match='nie udało się utworzyć procesu'):
        broker.run_candidate('exit 0', _TOML)


def test_broker_health_failure_is_infrastructure(monkeypatch):
    monkeypatch.setattr(grader, 'run_bash_sandboxed', lambda *args: (0.0, 'test awarii jq'))
    with pytest.raises(GradingInfrastructure, match='test awarii jq'):
        grader._evaluate_fixtures('exit 0')
