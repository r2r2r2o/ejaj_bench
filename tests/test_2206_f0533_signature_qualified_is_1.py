"""test_2206_f0533_signature_qualified_is_1 — wyodrębnione z tests/test_shard10_f0533_signature_qualified.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-u-move-i-kolejnosc-oceny")


NEG = (
    "Bez sygnatur f i typu: samo std::move to tylko rzutowanie do rvalue "
    "(przenoszen), nie move. Kolejność oceny argumentów nieokreślona "
    "(unspecified), nie niezdefiniowana (undefined) — g(a) przed albo po. "
    "Przeniesiony obiekt standardowy jest ważny, ale zwykle nie gwarantowanie "
    "pusty. Poprawka: osobne wywołanie przed wywołaniem, nie dwa użycia w jedno "
    "wywołanie (sekwencji)."
)


def test_f0533_signature_qualified_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0

