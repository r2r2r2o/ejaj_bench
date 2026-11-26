"""test_0597_broken_repos_do_not_pass — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.mini_repos import BANK, PASSWORD, SLUGIFY
from localbench.mini_swe import Sandbox, grade_repo
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_broken_repos_do_not_pass():
    """Stan poczatkowy (z bugiem) nie moze przechodzic testow - inaczej benchmark nic nie mierzy."""
    for repo in (SLUGIFY, PASSWORD, BANK):
        sb = Sandbox(repo)
        try:
            assert not grade_repo(sb.root, repo)["passed"], repo.name
        finally:
            sb.cleanup()

