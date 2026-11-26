"""Launcher integration with a disposable stand-in CLI (no model or sandbox override)."""
from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "uruchom_wsl.py"


def check_supervisor(tmp_path, scenario, expected):
    source, state = tmp_path / "mounted repo", tmp_path / "private state"
    source.mkdir()
    pkg = source / "localbench"
    pkg.mkdir()
    (source / "api_key.txt").write_text("fixture must not be copied")
    (source / "requirements.txt").touch()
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
               "files": ["localbench/__main__.py", "requirements.txt", "api_key.txt"],
               "args": ["run", f"--output={relative_output}", "--only", "a model & more",
                        "--task", "some-task"], "python": sys.executable, "prepare": False}
    cmd = [sys.executable, str(SCRIPT), "--linux-worker"]
    env = {**os.environ, "XDG_STATE_HOME": str(state), "FIXTURE_SCENARIO": scenario,
           "LOCALBENCH_UNSAFE_EXEC": "1"}
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, env=env, text=True)
    assert proc.stdin is not None and proc.stdout is not None
    try:
        proc.stdin.write(json.dumps(payload))
        proc.stdin.close()
        if scenario == "cancel":
            deadline = time.monotonic() + 20
            while not (dest / "checkpoint.json").is_file():
                assert proc.poll() is None, proc.stdout.read() if proc.poll() is not None else ""
                assert time.monotonic() < deadline, "checkpoint was not mirrored during the run"
                time.sleep(.05)
            (dest / ".cancel").touch()
        rc = proc.wait(timeout=20)
        log = proc.stdout.read()
        assert rc == expected, log
    finally:
        if proc.poll() is None:
            (dest / ".cancel").touch()
            try:
                proc.wait(timeout=25)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait(timeout=10)
        proc.stdout.close()
    if scenario == "refused":
        assert "refused" in log
        assert not (dest / "checkpoint.json").exists()
    else:
        assert json.loads((dest / "checkpoint.json").read_text()) == {"saved": True}
        marker = "interrupted.json" if scenario == "cancel" else "latest.md"
        assert (dest / marker).is_file()
        assert not (dest / "unfinished.json.tmp").exists()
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
    assert "-- run" in result.stdout


def test_autobench_cannot_redirect_child_output_after_bench_args():
    from tools.uruchom_wsl import plan_args

    for args in (("--bench-args", "--output", "other"), ("--bench-args=--output=other",)):
        with unittest.TestCase().assertRaisesRegex(ValueError, "--output"):
            plan_args(["autobench", "--models-dir", "/models", *args], "test-id")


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


if __name__ == "__main__":
    unittest.main()
