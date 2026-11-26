"""test_0901_mini_swe_srodowisko_agenta_bez_sekretow — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.mini_swe import Sandbox
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_mini_swe_srodowisko_agenta_bez_sekretow():
    """Wada #53: `Sandbox.run` dawał agentowi PEŁNE `os.environ` harnessu.

    Zmierzone (przed naprawą), z `OPENAI_API_KEY` ustawionym w procesie:

        sb.run('python -c "…print(os.environ)"')  ->  sk-SEKRET-TESTOWY-123

    Agent ma `python -c`, więc allowlista poleceń niczego nie chroni — środowisko
    musi być czyste, tak jak w piaskownicy oceny (`sandbox._clean_env`). Przy okazji
    sprawdzamy, że zwykła praca agenta dalej działa (python/pytest, zapis w repo).
    """
    import os
    import sys

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.mini_swe import Sandbox
    from localbench.mini_repos import get_repos

    stare = os.environ.get("OPENAI_API_KEY")
    os.environ["OPENAI_API_KEY"] = "sk-SEKRET-TESTOWY-123"
    os.environ["BENCH_SECRET"] = "haslo-harnessu"
    sb = Sandbox(get_repos()[0])
    try:
        out = sb.run('python -c "import os;print(os.environ.get(\'OPENAI_API_KEY\'));'
                     'print(os.environ.get(\'BENCH_SECRET\'))"')
        assert "sk-SEKRET-TESTOWY-123" not in out, f"sekret wyciekł do agenta: {out[:200]}"
        assert "haslo-harnessu" not in out
        # legalna praca agenta nadal działa
        assert "42" in sb.run('python -c "print(6*7)"')
        assert "exit=0" in sb.run("pytest --version")
    finally:
        sb.cleanup()
        if stare is None:
            os.environ.pop("OPENAI_API_KEY", None)
        else:
            os.environ["OPENAI_API_KEY"] = stare
        os.environ.pop("BENCH_SECRET", None)

