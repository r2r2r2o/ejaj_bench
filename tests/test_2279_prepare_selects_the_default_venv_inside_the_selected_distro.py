"""test_2279_prepare_selects_the_default_venv_inside_the_selected_distro — wyodrębnione z tests/test_wsl_launcher.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from unittest.mock import patch
import subprocess
import unittest

if __name__ == "__main__":
    unittest.main()


def test_prepare_selects_the_default_venv_inside_the_selected_distro():
    from tools.uruchom_wsl import select_wsl_python

    wsl = ["wsl.exe", "--distribution", "Ubuntu-26.04", "--exec"]
    with patch("tools.uruchom_wsl.subprocess.check_output", return_value=b"/home/actual\n"), \
         patch("tools.uruchom_wsl.subprocess.run", return_value=subprocess.CompletedProcess([], 1)):
        assert select_wsl_python(wsl, None, True) == (
            "/home/actual/.venvs/localbench/bin/python", "/home/actual/.venvs/localbench")

