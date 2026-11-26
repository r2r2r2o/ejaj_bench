"""test_2055_stara_teza_nie_przechodzi — wyodrębnione z tests/test_shard10_f0495_empty_200.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-h-kod-204-a-200")


def test_stara_teza_nie_przechodzi():
    odp = ("Odpowiedź 200 znaczy OK, oto treść — klient ma prawo oczekiwać ciała i nagłówka "
           "Content-Length. Puste ciało przy 200 jest sprzeczne z tym kontraktem: część klientów "
           "traktuje to jako błąd parsowania. Poprawna odpowiedź to 204 NO CONTENT — bez ciała "
           "i bez Content-Length. DELETE ma być idempotentny, więc drugie wywołanie powinno dać "
           "ten sam status 204.")
    assert _evaluate(TASK, odp)[0] < 2 / 3

