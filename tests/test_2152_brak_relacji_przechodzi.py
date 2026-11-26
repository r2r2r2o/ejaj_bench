"""test_2152_brak_relacji_przechodzi — wyodrębnione z tests/test_shard10_f0519_dax_relationship.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-h-metryka-nie-liczy")


MISSING_REL = ("Wiersze wizualizacji pochodzą z tabeli rozłącznej bez relacji, więc filtr nie "
               "dociera; SUMX po tej samej tabeli faktów nie tworzy ścieżki filtrowania. Trzeba "
               "relacji albo miary z kontekstem filtru; kolumna obliczana liczy na poziomie wiersza.")


def test_brak_relacji_przechodzi():
    assert _evaluate(TASK, MISSING_REL)[0] == 1.0

