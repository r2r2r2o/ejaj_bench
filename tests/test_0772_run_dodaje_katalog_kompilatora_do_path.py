"""test_0772_run_dodaje_katalog_kompilatora_do_path — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import os
import sys
import pytest
pytestmark = [pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_run_dodaje_katalog_kompilatora_do_path(tmp_path, monkeypatch):
    """Uruchomienie dostaje PATH z katalogiem kompilatora (druga linia obrony po -static)."""
    from localbench import native

    bin_dir = tmp_path / "mingw64" / "bin"
    bin_dir.mkdir(parents=True)

    env_path = tmp_path / "bin"
    env_path.mkdir()
    monkeypatch.setenv("PATH", str(env_path))

    wywolania = {}

    class _Proc:
        returncode = 0
        stdout = "ok"
        stderr = ""

    def fake_run(cmd, cwd, timeout, env, input, **kw):
        wywolania["env"] = env
        return _Proc()

    # Po #90 uruchamianie przechodzi przez wspólny worker, nie przez gołe
    # subprocess.run; sprawdzamy tę samą obserwowalną właściwość PATH.
    from localbench import sandbox
    monkeypatch.setattr(sandbox, "worker_run", fake_run)
    native._run(["x"], cwd=str(tmp_path), timeout_s=1, memory_mb=None,
                extra_path=str(bin_dir))
    assert wywolania["env"]["PATH"].split(os.pathsep)[0] == str(bin_dir)

