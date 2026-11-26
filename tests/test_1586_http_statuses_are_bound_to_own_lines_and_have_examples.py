"""test_1586_http_statuses_are_bound_to_own_lines_and_have_examples — wyodrębnione z tests/test_shard08_structured.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_http_statuses_are_bound_to_own_lines_and_have_examples():
 t=get_task('prog-http')
 correct='301: trwałe przekierowanie, np. przeniesiona strona.\n401: brak uwierzytelnienia, np. nie podano tokenu.\n403: brak uprawnień, np. użytkownik bez roli.\n429: zbyt wiele żądań, np. przekroczony limit.'
 swapped=correct.replace('401: brak uwierzytelnienia','401: brak uprawnień').replace('403: brak uprawnień','403: brak uwierzytelnienia')
 assert _evaluate(t,correct)[0]==1
 assert _evaluate(t,swapped)[0]<1

