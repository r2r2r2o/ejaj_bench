"""test_0893_piaskownica_nie_pozwala_pisac_poza_katalogiem — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import pytest
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_piaskownica_nie_pozwala_pisac_poza_katalogiem(tmp_path):
    """Wady #44 i #45: kod z zadania pisał do PRAWDZIWEGO /tmp.

    Zmierzone (przed naprawą):
      * `run_bash_sandboxed("printf 'WYCIEKLO' > /tmp/confirm_escape.txt")` —
        plik powstawał w prawdziwym /tmp; `unshare` miał tylko `-rn` (sieć),
        bez warstwy montowań (`-m`),
      * `run_python_sandboxed("open('/tmp/py_esc.txt','w')")` — to samo; montowania
        były, ale tmpfs nie obejmował /tmp,
      * `localbench sandbox` raportował „wszystkie testy izolacji przeszły”,
        bo sprawdzał ODCZYT (/home, /etc) i sieć, a nie ZAPIS poza katalogiem.

    Skutek: pliki zostawały po zakończeniu oceny i były wspólne dla wszystkich
    zadań — jedno zadanie mogło wpłynąć na wynik innego.
    """
    import sys
    import os

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.sandbox import (run_bash_sandboxed, run_python_sandboxed,
                                    _netns_available)

    if not _netns_available():
        import pytest
        pytest.skip("brak netns — piaskownica bez izolacji, test nie ma czego mierzyć")

    znacznik_py = "/tmp/lb-test-escape-python.txt"
    znacznik_sh = "/tmp/lb-test-escape-bash.txt"
    for p in (znacznik_py, znacznik_sh):
        if os.path.exists(p):
            os.remove(p)

    run_python_sandboxed(f"open({znacznik_py!r},'w').write('x')", timeout_s=20)
    assert not os.path.exists(znacznik_py), \
        "kod Pythona utworzył plik poza katalogiem zadania"

    run_bash_sandboxed(f"printf x > {znacznik_sh}", timeout_s=15)
    assert not os.path.exists(znacznik_sh), \
        "skrypt bash utworzył plik poza katalogiem zadania"

    # legalne zadania nadal muszą działać — inaczej „naprawa” zepsuje ocenianie
    r = run_python_sandboxed("x = 1", "assert x == 1\nprint('PASS')", timeout_s=20)
    assert r["passed"] is True, f"legalny kod Pythona przestał przechodzić: {r}"

    score, opis = run_bash_sandboxed(
        "printf 'ala ma kota\\n' > wynik.txt",
        checks=[("file_contains", "wynik.txt::ala")], timeout_s=15)
    assert score == 1.0, f"legalny skrypt bash przestał dostawać punkty: {opis[:200]}"

