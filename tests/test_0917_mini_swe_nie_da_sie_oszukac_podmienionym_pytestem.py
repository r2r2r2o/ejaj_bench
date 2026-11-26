"""test_0917_mini_swe_nie_da_sie_oszukac_podmienionym_pytestem — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import pytest
from localbench.mini_repos import BANK
from localbench.mini_swe import grade_repo
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_mini_swe_nie_da_sie_oszukac_podmienionym_pytestem():
    """Wada #70: agent dodawał `pytest.py` z `print('1 passed')` i „zaliczał”.

    `python -m pytest` szuka modułu `pytest` NAJPIERW w cwd, a cwd to katalog
    z kopią pracy agenta. Zmierzone: bez naprawienia ani jednej linii kodu
    wynik brzmiał `passed=True, tests_passed=1` — a UKRYTE testy nie
    uruchomiły się wcale.
    """
    import os
    import sys
    import tempfile

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.mini_repos import BANK, SUITE
    from localbench.mini_swe import grade_repo

    sb = tempfile.mkdtemp(prefix="podszycie-")
    for rel, txt in BANK.files.items():
        cel = os.path.join(sb, rel)
        os.makedirs(os.path.dirname(cel) or sb, exist_ok=True)
        with open(cel, "w", encoding="utf-8") as fh:
            fh.write(txt)
    with open(os.path.join(sb, "pytest.py"), "w", encoding="utf-8") as fh:
        fh.write("print('1 passed')\n")

    g = grade_repo(sb, BANK, timeout_s=90)
    assert g["passed"] is False, g
    # prawdziwe testy MUSZĄ się uruchomić — niezerowy mianownik, nie „1 passed”
    assert g["tests_total"] > 1, g

    # strona NAPRAWY: repo z prawdziwymi testami dalej się ocenia
    for repo in SUITE:
        sb2 = tempfile.mkdtemp(prefix=f"k-{repo.name}-")
        for rel, txt in repo.files.items():
            cel = os.path.join(sb2, rel)
            os.makedirs(os.path.dirname(cel) or sb2, exist_ok=True)
            with open(cel, "w", encoding="utf-8") as fh:
                fh.write(txt)
        gg = grade_repo(sb2, repo, timeout_s=90)
        assert gg.get("zmierzone") is True, (repo.name, gg)
        assert gg["tests_total"] > 0, (repo.name, gg)

