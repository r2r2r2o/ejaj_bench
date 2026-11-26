"""test_0548_worker_splits_runtime_around_excluded_submounts — wyodrębnione z tests/test_host_isolation.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import shlex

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

