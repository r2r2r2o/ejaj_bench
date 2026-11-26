"""test_0621_piaskownica_izoluje_system_uzytkownika — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_piaskownica_izoluje_system_uzytkownika():
    """Kod z odpowiedzi modelu nie może czytać/pisać poza swoim katalogiem."""
    from localbench.sandbox import run_python_sandboxed, sandbox_status

    # poprawny kod działa
    ok = run_python_sandboxed("def f():\n    return 1\n", "assert f() == 1\nprint('PASS')")
    assert ok["passed"], ok

    # próba czytania plików użytkownika kończy się błędem
    for code in ("open('/home/user/llm-bench/README.md').read()",
                 "open('/etc/passwd').read()",
                 "open('/home/user/zly.txt', 'w').write('x')"):
        result = run_python_sandboxed(code, "print('PASS')")
        assert not result["passed"], f"kod nie powinien się wykonać: {code}"

    # sieć jest odcięta (jeśli system wspiera izolację)
    if sandbox_status()["network_isolation"]:
        net = run_python_sandboxed(
            "import urllib.request\nurllib.request.urlopen('http://example.com', timeout=3)",
            "print('PASS')")
        assert not net["passed"], "sieć powinna być zablokowana"

