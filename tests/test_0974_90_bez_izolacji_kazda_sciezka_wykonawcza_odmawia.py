"""test_0974_90_bez_izolacji_kazda_sciezka_wykonawcza_odmawia — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_90_bez_izolacji_kazda_sciezka_wykonawcza_odmawia(tmp_path):
    """JEDNA polityka: Python/RPC/bash/native/SWE/_evaluate — zero uruchomien."""
    import sys
    from localbench import (mini_swe, native, native_ext, quality,
                            rpc_grader, sandbox)
    from localbench.mini_repos import get_repos
    from localbench.tasks import get_task

    znacznik = tmp_path / "nie_powinien_powstac.txt"
    with sandbox.bez_izolacji("kontrprzyklad #90"):
        pol = sandbox.exec_policy()
        assert pol["mode"] == "refused" and not pol["exec_allowed"]
        assert sandbox.require_host_isolation()["blocked"] is True
        assert sandbox.sandbox_status()["exec_allowed"] is False

        a = sandbox.run_python_sandboxed("x = 1", "assert x == 1\nprint('PASS')",
                                         timeout_s=10)
        b = sandbox.run_python_sandboxed("print('PASS')", timeout_s=10)
        c = sandbox.run_bash_sandboxed(f"echo x > {znacznik}", timeout_s=10)
        d = rpc_grader.run_rpc("x = 1", "assert x == 1", None, 10, 256,
                               sandbox._framed_command, sandbox._limits_kwargs,
                               sandbox._clean_env, sys.executable)
        e = native._run(["echo", "x"], str(tmp_path), 10, 256)
        f = native_ext._run(["echo", "x"], str(tmp_path), 10)
        g = mini_swe.grade_repo(str(tmp_path), get_repos()[0], timeout_s=10)
        for nazwa, wynik in (("python RPC", a), ("python stdout", b),
                             ("rpc_grader bezposrednio", d), ("native", e),
                             ("native_ext", f), ("mini_swe", g)):
            assert wynik.get("blocked") is True, f"{nazwa}: brak blokady"
            assert "POMINIĘTO: INFRASTRUKTURA" in str(wynik.get("output", "")), nazwa
        assert c[0] == 0.0 and "POMINIĘTO: INFRASTRUKTURA" in c[1]
        assert not znacznik.exists(), "kod bash zostal URUCHOMIONY mimo odmowy"
        try:
            quality._evaluate(get_task("kod-fizzbuzz"),
                              "```python\nprint('PASS')\n```")
            raise AssertionError("_evaluate nie odmowilo")
        except Exception as exc:
            assert "INFRASTRUKTURA" in str(exc), str(exc)[:150]

    # Po wyjsciu z kontekstu izolacja wraca (cache nie jest zatruty).
    assert sandbox.exec_policy()["mode"] == "isolated"
    assert sandbox.require_host_isolation() is None

