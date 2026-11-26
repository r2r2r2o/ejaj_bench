"""test_2202_f0532_as_written_is_1 — wyodrębnione z tests/test_shard10_f0532_as_written.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-v-kolejnosc-inicjalizacji-pol")


NEG = (
    "Jak napisano: deklaracje i lista inicjalizacyjna zgadzają się (pojemnosc_ "
    "przed dane_), więc kolejność jest poprawna; ostrzeżenie nie dotyczy tego "
    "kodu. Losowy rozmiar musiałby pochodzić z innej klasy, gdzie kolejność "
    "w klasie i na liście inicjalizacyjnej się różnią — inicjalizacyjn ini "
    "zawsze po deklaracji."
)


def test_f0532_as_written_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0

