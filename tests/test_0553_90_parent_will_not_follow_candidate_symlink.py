"""test_0553_90_parent_will_not_follow_candidate_symlink — wyodrębnione z tests/test_host_isolation.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
from localbench import sandbox
import pytest

def _require_worker():
    policy = sandbox.exec_policy()
    if policy["mode"] != "isolated":
        pytest.skip("test wykonania wymaga zweryfikowanego workera: " + policy["reason"])


def _sentinel(tmp_path):
    p = tmp_path / "host-owned.txt"
    p.write_text("LOCAL-SECRET-ONLY-FOR-TEST", encoding="utf-8")
    return p


def _intact(path):
    assert path.read_text(encoding="utf-8") == "LOCAL-SECRET-ONLY-FOR-TEST"
    assert (path.stat().st_mode & 0o777) != 0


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

