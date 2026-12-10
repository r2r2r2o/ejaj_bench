"""test_0975_90_unsafe_exec_jest_jawny_i_nigdy_nie_mowi_safe — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import pathlib
import os
import sys
from proc_zegar import zegar

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _89_korzen():
    import pathlib
    return pathlib.Path(__file__).resolve().parent.parent


def test_90_unsafe_exec_jest_jawny_i_nigdy_nie_mowi_safe(monkeypatch, tmp_path):
    """Jawna zgoda dziala, ale wynik nie udaje bezpiecznego pomiaru."""
    import subprocess
    import sys
    from localbench import sandbox
    monkeypatch.setenv("LOCALBENCH_UNSAFE_EXEC", "1")
    with sandbox.bez_izolacji("test trybu unsafe"):
        pol = sandbox.exec_policy()
        assert pol["mode"] == "unsafe" and pol["exec_allowed"] and pol["unsafe"]
        assert sandbox.sandbox_status()["exec_mode"] == "unsafe"
        r = sandbox.run_python_sandboxed("print('PASS')", timeout_s=20)
        assert r.get("unsafe") is True and r.get("isolated") is False
        assert r.get("safe") is False, "unsafe NIE moze raportowac safe=True"
        assert "LOCALBENCH_UNSAFE_EXEC" in r.get("unsafe_note", "")
        # Bramka CI/CLI ma odmowic zielonego wyniku w trybie unsafe.
        proc = subprocess.run([sys.executable, "-m", "localbench.cli", "sandbox"],
                             cwd=str(_89_korzen()), capture_output=True, text=True,
                             timeout=zegar(90), env={**os.environ,
                                              "LOCALBENCH_FORCE_NO_ISOLATION": "1"})
        assert proc.returncode == 1 and "tryb UNSAFE" in proc.stdout

