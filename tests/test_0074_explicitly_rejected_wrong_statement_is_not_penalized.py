"""test_0074_explicitly_rejected_wrong_statement_is_not_penalized — wyodrębnione z tests/test_audit_grpc_streaming.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_explicitly_rejected_wrong_statement_is_not_penalized():
 t=get_task('grpc-rodzaje-wywolan')
 txt=('Unary profil. Server streaming: nieprawda, że klient wysyła kolejne fragmenty, serwer zwraca jeden wynik. '
      'Server streaming: serwer wysyła strumień logów. Client streaming: klient wysyła kolejne fragmenty, serwer zwraca jeden wynik. Bidirectional: czat.')
 assert _evaluate(t,txt)[0]==1

