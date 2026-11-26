"""test_1978_stara_teza_braku_standardu_nie_przechodzi — wyodrębnione z tests/test_shard10_f0479_rfc9535.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-u-jsonpath")


def test_stara_teza_braku_standardu_nie_przechodzi():
    odp = ("a) $..c zwraca 1, 2, 3 — wszystkie wartości c rekurencyjnie. "
           "b) Descendant szuka w całym drzewie, a $.a.b[*].c to ścieżka dokładna. "
           "c) $..* zwraca każdy węzeł — skan całego drzewa, kosztowne. "
           "d) Brak standardu: istnieje propozycja RFC, ale implementacje różnią się dialektami.")
    assert _evaluate(TASK, odp)[0] < 2 / 3

