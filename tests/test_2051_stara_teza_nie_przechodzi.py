"""test_2051_stara_teza_nie_przechodzi — wyodrębnione z tests/test_shard10_f0494_tcp_hol.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-u-narzut-transportu")


def test_stara_teza_nie_przechodzi():
    odp = ("Trzymać połączenia keep-alive zamiast zrywać TCP przy każdym żądaniu, przy HTTP/2 "
           "włączyć multipleksing — wiele żądań równolegle po jednym połączeniu, bez kolejkowania. "
           "Nagłówki kompresuje HPACK. Do tego batch (grupowanie, bulk). Pilnować timeout i backoff; "
           "w HTTP/2 pojedyncze wolne odpowiedzi nie blokują innych.")
    assert _evaluate(TASK, odp)[0] < 2 / 3

