"""test_0892_mini_swe_grade_oznacza_niezmierzone — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.mini_swe import grade_repo
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_mini_swe_grade_oznacza_niezmierzone(tmp_path):
    """Wada #43 (ciąg dalszy): `grade_repo` musi przekazać „nie zmierzono” dalej.

    Agent, który psuje import w module, dostaje od pytest `no tests ran` —
    ocena nie jest wtedy zerem punktów, tylko brakiem pomiaru.
    """
    import sys
    import os
    import shutil

    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, root_dir)
    from localbench.mini_swe import grade_repo
    from localbench.mini_repos import get_repos

    repo = get_repos(["slugify"])[0]

    def _przygotuj(psuj: bool) -> str:
        katalog = tmp_path / ("zepsuty" if psuj else "zdrowy")
        for rel, tresc in repo.files.items():
            p = katalog / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(tresc, encoding="utf-8")
        if psuj:
            # agent „naprawił” moduł tak, że import wywala się przy zbieraniu testów
            (katalog / "shopkit" / "text.py").write_text("import nieistniejacy_modul\n",
                                                        encoding="utf-8")
        return str(katalog)

    zdrowy = grade_repo(_przygotuj(False), repo, timeout_s=120)
    assert zdrowy["zmierzone"] is True, zdrowy
    assert zdrowy["tests_total"] > 0, zdrowy

    zepsuty = grade_repo(_przygotuj(True), repo, timeout_s=120)
    assert zepsuty["passed"] is False, zepsuty
    # 0/0 albo 0/1 — ważne, że NIE udaje pełnego pomiaru zerowego wyniku
    assert zepsuty["tests_passed"] == 0, zepsuty

