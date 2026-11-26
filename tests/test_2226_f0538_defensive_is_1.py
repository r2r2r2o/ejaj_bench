"""test_2226_f0538_defensive_is_1 — wyodrębnione z tests/test_shard10_f0538_no_ranking.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("wcf-bindingi")


NEG = (
    "basicHttpBinding: interoperacyjność (SOAP 1.1, WS-I), konfigurowalne "
    "bezpieczeństwo; wsHttpBinding: WS-* z niezawodnością i bezpieczeństwem "
    "(SOAP 1.2); netTcpBinding: binarny TCP do sieci wewnętrznej (intranet), "
    "szybki przy zgodnych klientach .NET. Wybór po protokole i kliencie, "
    "nie po rankingu."
)


def test_f0538_defensive_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0

