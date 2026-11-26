"""test_2052_tcp_hol_przechodzi — wyodrębnione z tests/test_shard10_f0494_tcp_hol.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-u-narzut-transportu")


def test_tcp_hol_przechodzi():
    odp = ("Połączenia keep-alive (TCP), multipleksing HTTP/2, kompresja nagłówków HPACK, "
           "batch/bulk grupowanie operacji, timeout i backoff. Ale utrata pakietu blokuje "
           "wszystkie strumienie naraz — TCP head-of-line blocking zostaje.")
    assert _evaluate(TASK, odp)[0] == 1.0

