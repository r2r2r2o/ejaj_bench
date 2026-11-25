"""Regresja F0494: rest-u-narzut-transportu — TCP HoL zostaje.

Multipleksing HTTP/2 usuwa kolejkowanie warstwy HTTP, ale utrata pakietu
stalluje wszystkie strumienie współdzielonego połączenia. Teza „bez
kolejkowania / nie blokują" zbijana do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-u-narzut-transportu")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_stara_teza_nie_przechodzi():
    odp = ("Trzymać połączenia keep-alive zamiast zrywać TCP przy każdym żądaniu, przy HTTP/2 "
           "włączyć multipleksing — wiele żądań równolegle po jednym połączeniu, bez kolejkowania. "
           "Nagłówki kompresuje HPACK. Do tego batch (grupowanie, bulk). Pilnować timeout i backoff; "
           "w HTTP/2 pojedyncze wolne odpowiedzi nie blokują innych.")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_tcp_hol_przechodzi():
    odp = ("Połączenia keep-alive (TCP), multipleksing HTTP/2, kompresja nagłówków HPACK, "
           "batch/bulk grupowanie operacji, timeout i backoff. Ale utrata pakietu blokuje "
           "wszystkie strumienie naraz — TCP head-of-line blocking zostaje.")
    assert _evaluate(TASK, odp)[0] == 1.0
