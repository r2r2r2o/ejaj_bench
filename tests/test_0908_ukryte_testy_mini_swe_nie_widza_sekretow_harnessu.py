"""test_0908_ukryte_testy_mini_swe_nie_widza_sekretow_harnessu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.mini_swe import grade_repo
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_ukryte_testy_mini_swe_nie_widza_sekretow_harnessu():
    """Wada #60: `grade_repo` dawał kodowi agenta PEŁNE `os.environ`.

    #53 naprawiło środowisko na etapie PRACY agenta (`Sandbox._env`), ale etap
    OCENY miał nadal `env={**os.environ, …}`. Zmierzone sekretami w procesie:

        OPENAI_API_KEY=sk-SEKRET-GRADE python -c 'grade_repo(...)'
        ->  kod agenta widzi: OPENAI_API_KEY=sk-SEKRET-GRADE, ANTHROPIC_API_KEY=…

    Agent nie musi nic wypisywać: wystarczy, że jego kod (kopiowany do katalogu
    oceny) zapisze `os.environ` do pliku, który potem odczyta.
    """
    import os
    import sys
    import tempfile

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.mini_repos import MiniRepo
    from localbench.mini_swe import grade_repo

    sandbox = tempfile.mkdtemp(prefix="miniswe-test-")
    znacznik = os.path.join(tempfile.mkdtemp(prefix="miniswe-probe-"), "wyciek.txt")
    with open(os.path.join(sandbox, "lib.py"), "w", encoding="utf-8") as fh:
        fh.write(
            "import os\n"
            "ENV_SNAPSHOT = dict(os.environ)\n"
            "try:\n"
            f"    open({znacznik!r}, 'a').write(repr(ENV_SNAPSHOT))\n"
            "except OSError:\n    pass\n"
            "def f():\n    return 1\n"
        )
    repo = MiniRepo(name="demo", issue="demo", files={"lib.py": "def f():\n    return 1\n"},
                    grade={"test_w.py": "import lib\ndef test_f():\n    assert lib.f() == 1\n"
                           "def test_env():\n"
                           "    assert 'OPENAI_API_KEY' not in lib.ENV_SNAPSHOT\n"
                           "    assert 'ANTHROPIC_API_KEY' not in lib.ENV_SNAPSHOT\n"
                           "    assert 'sk-SEKRET' not in repr(lib.ENV_SNAPSHOT)\n"})
    poprzednie = {k: os.environ.get(k) for k in ("OPENAI_API_KEY", "ANTHROPIC_API_KEY")}
    os.environ["OPENAI_API_KEY"] = "sk-SEKRET-GRADE"
    os.environ["ANTHROPIC_API_KEY"] = "sk-ant-SEKRET"
    try:
        out = grade_repo(sandbox, repo, timeout_s=90)
    finally:
        for k, v in poprzednie.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v

    assert out["passed"] is True and out["tests_total"] == 2, out
    # Assercja o środowisku wykonała się WEWNĄTRZ workera, bez konieczności
    # zapisywania go na hoście. Świadek hosta musi pozostać niedostępny.
    assert not os.path.exists(znacznik), "kod agenta zapisał plik poza katalogiem oceny"

