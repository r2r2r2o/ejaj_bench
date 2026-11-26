"""Launcher integration with a disposable stand-in CLI (no model or sandbox override)."""
from __future__ import annotations

import json
import os
from pathlib import Path
import queue
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "uruchom_wsl.py"


def check_supervisor(tmp_path, scenario, expected):
    source, state = tmp_path / "mounted repo", tmp_path / "private state"
    source.mkdir()
    pkg = source / "localbench"
    pkg.mkdir()
    (source / "api_key.txt").write_text("fixture must not be copied")
    (source / "requirements.txt").touch()
    (source / "tools").mkdir()
    (source / "tools" / "przygotuj_narzedzia.py").write_text("raise SystemExit(1)\n")
    (pkg / "__main__.py").write_text('''
import json, os, signal, sys, time
from pathlib import Path
assert "LOCALBENCH_UNSAFE_EXEC" not in os.environ
scenario = os.environ["FIXTURE_SCENARIO"]
if sys.argv[1] == "sandbox":
    print(json.dumps({"status": {"exec_mode": "refused" if scenario == "refused" else "isolated"}}))
    sys.exit(0)  # The real sandbox CLI can also return 0 on refusal.
assert sys.argv[1] == "run"
assert not Path("api_key.txt").exists()
assert sys.argv[3:] == ["--only", "a model & more", "--task", "some-task"]
out = Path(sys.argv[2].split("=", 1)[1]); out.mkdir(parents=True, exist_ok=True)
def finish(sig, frame):
    (out / "interrupted.json").write_text('{"saved": true}')
    sys.exit(0)
signal.signal(signal.SIGINT, finish)
assert os.environ.get("FORCE_COLOR") == "1" and not os.environ.get("NO_COLOR")
print("\\033[32mprogress: żywy\\033[0m", flush=True)
print("live stderr", file=sys.stderr, flush=True)
(out / "checkpoint.json").write_text('{"saved": true}')
(out / "unfinished.json.tmp").write_text('{')
if scenario == "cancel":
    while True: time.sleep(.03)
else:
    (out / "latest.md").write_text("complete")
''', encoding="utf-8")
    run_id = "20261126T000000Z-abcdef123456"
    relative_output = f"results with spaces/{run_id}"
    dest = source / relative_output
    dest.mkdir(parents=True)
    payload = {"source": str(source), "run_id": run_id, "output": relative_output,
               "files": ["localbench/__main__.py", "requirements.txt", "api_key.txt",
                         "tools/przygotuj_narzedzia.py"],
               "args": ["run", f"--output={relative_output}", "--only", "a model & more",
                        "--task", "some-task"], "python": sys.executable,
               "prepare": scenario == "partial-prepare",
               "color": "always"}
    cmd = [sys.executable, str(SCRIPT), "--linux-worker"]
    env = {**os.environ, "XDG_STATE_HOME": str(state), "FIXTURE_SCENARIO": scenario,
           "LOCALBENCH_UNSAFE_EXEC": "1", "NO_COLOR": "1"}
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, env=env, text=True)
    assert proc.stdin is not None and proc.stdout is not None
    stdout = proc.stdout
    output = []
    live = queue.Queue()

    def read_console():
        for line in stdout:
            output.append(line)
            live.put(line)

    reader = threading.Thread(target=read_console, daemon=True)
    reader.start()
    try:
        proc.stdin.write(json.dumps(payload))
        proc.stdin.close()
        if scenario == "cancel":
            deadline = time.monotonic() + 20
            while not (dest / "checkpoint.json").is_file():
                assert proc.poll() is None, "".join(output)
                assert time.monotonic() < deadline, "checkpoint was not mirrored during the run"
                time.sleep(.05)
            while True:
                line = live.get(timeout=5)
                if "live stderr" in line:
                    break
            assert "\x1b[32mprogress: żywy\x1b[0m" in "".join(output)
            assert proc.poll() is None
            (dest / ".cancel").touch()
        rc = proc.wait(timeout=20)
        reader.join(timeout=5)
        log = "".join(output)
        assert rc == expected, log
    finally:
        if proc.poll() is None:
            (dest / ".cancel").touch()
            try:
                proc.wait(timeout=25)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait(timeout=10)
        reader.join(timeout=5)
        proc.stdout.close()
    if scenario == "refused":
        assert "refused" in log
        assert not (dest / "checkpoint.json").exists()
    else:
        assert json.loads((dest / "checkpoint.json").read_text()) == {"saved": True}
        marker = "interrupted.json" if scenario == "cancel" else "latest.md"
        assert (dest / marker).is_file()
        assert not (dest / "unfinished.json.tmp").exists()
        console_file = (dest / "wsl-console.log").read_text(encoding="utf-8")
        assert "\x1b[32mprogress: żywy\x1b[0m" in console_file
        assert "live stderr" in console_file
        (dest / marker).unlink()
        recovery = subprocess.run(cmd, input=json.dumps({"source": str(source), "recover": run_id}),
                                  env=env, text=True, capture_output=True, timeout=15)
        assert recovery.returncode == 0, recovery.stdout + recovery.stderr
        assert (dest / marker).is_file()


def test_launcher_help_explains_forwarded_args_without_starting_wsl():
    result = subprocess.run([sys.executable, "-X", "utf8", str(SCRIPT), "--help"],
                            capture_output=True, encoding="utf-8", timeout=10)
    assert result.returncode == 0, result.stderr
    assert "--recover" in result.stdout
    assert "--color" in result.stdout
    assert "-- run" in result.stdout


def test_autobench_cannot_redirect_child_output_after_bench_args():
    from tools.uruchom_wsl import plan_args

    for args in (("--bench-args", "--output", "other"), ("--bench-args=--output=other",)):
        with unittest.TestCase().assertRaisesRegex(ValueError, "--output"):
            plan_args(["autobench", "--models-dir", "/models", *args], "test-id")


def test_wsl_reports_all_missing_prerequisites():
    from tools.uruchom_wsl import check_wsl

    commands = [subprocess.CompletedProcess([], 0, b"Python 3.10.12\n"),
                subprocess.CompletedProcess([], 0, b"setpriv help without new options\n")]
    with patch("tools.uruchom_wsl.subprocess.run", side_effect=commands):
        errors = check_wsl(["wsl.exe", "--exec"], "python3")
    assert len(errors) == 2
    assert "Python 3.10.12" in errors[0] and "3.11+" in errors[0]
    assert "--landlock-access" in errors[1] and "--seccomp-filter" in errors[1]


def test_wsl_prerequisites_allow_a_recent_python_and_both_setpriv_options():
    from tools.uruchom_wsl import check_wsl

    commands = [subprocess.CompletedProcess([], 0, b"Python 3.11.9\n"),
                subprocess.CompletedProcess([], 0, b"--landlock-access fs\n--seccomp-filter file\n")]
    with patch("tools.uruchom_wsl.subprocess.run", side_effect=commands):
        assert check_wsl(["wsl.exe", "--exec"], "python3.11") == []


def test_prepare_selects_the_default_venv_inside_the_selected_distro():
    from tools.uruchom_wsl import select_wsl_python

    wsl = ["wsl.exe", "--distribution", "Ubuntu-26.04", "--exec"]
    with patch("tools.uruchom_wsl.subprocess.check_output", return_value=b"/home/actual\n"), \
         patch("tools.uruchom_wsl.subprocess.run", return_value=subprocess.CompletedProcess([], 1)):
        assert select_wsl_python(wsl, None, True) == (
            "/home/actual/.venvs/localbench/bin/python", "/home/actual/.venvs/localbench")


def test_an_explicit_home_relative_python_is_resolved_in_wsl():
    from tools.uruchom_wsl import select_wsl_python

    with patch("tools.uruchom_wsl.subprocess.check_output", return_value=b"/home/actual\n"):
        runtime, create = select_wsl_python(["wsl.exe", "--exec"], "~/my venv/bin/python", False)
    assert (runtime, create) == ("/home/actual/my venv/bin/python", None)


@unittest.skipUnless(sys.platform == "linux", "Linux-side supervisor")
class LinuxSupervisorTests(unittest.TestCase):
    def check_scenario(self, scenario, expected):
        # Run with the standard library even on a WSL distro without pytest.
        scratch = Path.home() / ".cache"
        scratch.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="lb-wsl-test-", dir=scratch) as tmp:
            check_supervisor(Path(tmp), scenario, expected)

    def test_success_and_recovery(self):
        self.check_scenario("normal", 0)

    def test_cancel_mirrors_the_final_checkpoint(self):
        self.check_scenario("cancel", 130)

    def test_refusal_with_exit_zero_never_starts_run(self):
        self.check_scenario("refused", 2)

    def test_missing_optional_toolchain_still_runs_the_verified_worker(self):
        self.check_scenario("partial-prepare", 0)


if __name__ == "__main__":
    unittest.main()
