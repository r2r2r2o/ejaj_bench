"""test_2168_tryb_kwalifikowany_przechodzi — wyodrębnione z tests/test_shard10_f0523_date_mode.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-h-tabela-kalendarza")


QUALIFIED = ("Funkcje czasu potrzebują ciągłej tabeli dat bez luk, z kolumnami rok, miesiąc, "
             "kwartał, dzień, powiązanej relacją z faktami. Oznaczenie jako tabela dat jest "
             "wymagane w klasycznym time intelligence; powtórzone daty unieważniają klucz "
             "tabeli dat.")


def test_tryb_kwalifikowany_przechodzi():
    assert _evaluate(TASK, QUALIFIED)[0] == 1.0

