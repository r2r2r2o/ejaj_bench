"""test_2169_stare_absoluty_nie_przechodza — wyodrębnione z tests/test_shard10_f0523_date_mode.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-h-tabela-kalendarza")


OLD = ("Funkcje okresów wymagają tabeli dat oznaczonej jako taka, ciągłej bez luk, z kolumnami "
       "rok, miesiąc, kwartał, dzień, powiązanej z faktami. Oznaczenie zawsze trzeba oznaczyć "
       "w każdym trybie; przy powtórzonych wartościach wiersze mnożone.")


def test_stare_absoluty_nie_przechodza():
    assert _evaluate(TASK, OLD)[0] < 2 / 3

