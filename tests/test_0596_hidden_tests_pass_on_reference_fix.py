"""test_0596_hidden_tests_pass_on_reference_fix — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.mini_repos import BANK, PASSWORD, SLUGIFY
from localbench.mini_swe import Sandbox, grade_repo
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_hidden_tests_pass_on_reference_fix():
    """Kontrola jakosci ukrytych testow: poprawna naprawa musi dawac 100%."""
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
    from mock_llama import FIXES

    pairs = [
        (SLUGIFY, "slugify", "shopkit/text.py"),
        (PASSWORD, "vaultkit", "vaultkit/policy.py"),
        (BANK, "ledgerlite", "ledgerlite/account.py"),
    ]
    for repo, key, path in pairs:
        sb = Sandbox(repo)
        try:
            sb.write_file(path, FIXES[key])
            res = grade_repo(sb.root, repo)
            assert res["passed"], f"{repo.name}: {res['output'][:600]}"
        finally:
            sb.cleanup()

