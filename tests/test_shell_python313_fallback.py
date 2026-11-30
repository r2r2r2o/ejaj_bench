"""Kontrola wyboru interpretera bez uruchamiania benchmarku ani bramki."""
import os
from pathlib import Path
import subprocess

import pytest

ROOT = Path(__file__).resolve().parent.parent


@pytest.mark.skipif(os.name == "nt", reason="wymaga bash")
@pytest.mark.parametrize("fallback_valid", [True, False])
def test_run_all_fallback_313_bez_startu_benchmarku(tmp_path, fallback_valid):
    bins = tmp_path / "bin"
    bins.mkdir()
    log = tmp_path / "log"
    # dirname jest potrzebne przed sprawdzeniem Pythona, inne polecenia nie są
    # używane: obie atrapy zamiast benchmarku logują argumenty i kończą pracę.
    (bins / "dirname").symlink_to("/usr/bin/dirname")
    (bins / "python3").write_text('#!/bin/sh\nprintf "old:%s\\n" "$*" >> "$FAKE_LOG"\nexit 1\n')
    (bins / "python3.13").write_text(
        '#!/bin/sh\nprintf "new:%s\\n" "$*" >> "$FAKE_LOG"\n'
        + ('exit 1\n' if not fallback_valid else 'exit 0\n'))
    for f in (bins / "python3", bins / "python3.13"):
        f.chmod(0o755)
    env = {**os.environ, "PATH": str(bins), "FAKE_LOG": str(log)}
    env.pop("PYTHON", None)
    proc = subprocess.run(["/bin/bash", str(ROOT / "run_all.sh"), "--only", "model ze spacją"],
                          env=env, capture_output=True, text=True, timeout=10)
    calls = log.read_text().splitlines()
    assert calls[0].startswith("old:-c ")
    assert calls[1].startswith("new:-c ")
    if fallback_valid:
        assert proc.returncode == 0, proc.stderr
        assert calls[2] == "new:-m localbench doctor --only model ze spacją"
        assert calls[3].startswith("new:-m localbench run ")
        assert len(calls) == 4
    else:
        assert proc.returncode == 1 and "3.13" in proc.stderr
        assert len(calls) == 2
