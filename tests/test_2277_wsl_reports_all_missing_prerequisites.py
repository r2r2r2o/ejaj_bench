"""test_2277_wsl_reports_all_missing_prerequisites — wyodrębnione z tests/test_wsl_launcher.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from unittest.mock import patch
import subprocess
import unittest

if __name__ == "__main__":
    unittest.main()


def test_wsl_reports_all_missing_prerequisites():
    from tools.uruchom_wsl import check_wsl

    commands = [subprocess.CompletedProcess([], 0, b"Python 3.10.12\n"),
                subprocess.CompletedProcess([], 0, b"setpriv help without new options\n")]
    with patch("tools.uruchom_wsl.subprocess.run", side_effect=commands):
        errors = check_wsl(["wsl.exe", "--exec"], "python3")
    assert len(errors) == 2
    assert "Python 3.10.12" in errors[0] and "3.13+" in errors[0]
    assert "--landlock-access" in errors[1] and "--seccomp-filter" in errors[1]

