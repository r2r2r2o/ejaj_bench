"""test_2278_wsl_prerequisites_allow_a_recent_python_and_both_setpriv_options — wyodrębnione z tests/test_wsl_launcher.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from unittest.mock import patch
import subprocess
import unittest

if __name__ == "__main__":
    unittest.main()


def test_wsl_prerequisites_allow_a_recent_python_and_both_setpriv_options():
    from tools.uruchom_wsl import check_wsl

    commands = [subprocess.CompletedProcess([], 0, b"Python 3.13.0\n"),
                subprocess.CompletedProcess([], 0, b"--landlock-access fs\n--seccomp-filter file\n")]
    with patch("tools.uruchom_wsl.subprocess.run", side_effect=commands):
        assert check_wsl(["wsl.exe", "--exec"], "python3.13") == []

