import json
from pathlib import Path
from localbench.quality import _evaluate
from localbench.tasks import get_task

answer=json.loads((Path(__file__).parent/'f0221_original_answer.json').read_text())
def test_original_reference_and_correct_cardinalities():
 t=get_task('grpc-rodzaje-wywolan')
 assert _evaluate(t,answer)[0]<2/3
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3
 correct='Unary: jedno żądanie i odpowiedź, np. profil. Server streaming: klient wysyła jedno zapytanie, serwer wysyła strumień logów. Client streaming: klient wysyła kolejne fragmenty pliku, serwer zwraca jeden wynik uploadu. Bidirectional: czat.'
 assert _evaluate(t,correct)[0]==1

def test_explicitly_rejected_wrong_statement_is_not_penalized():
 t=get_task('grpc-rodzaje-wywolan')
 txt=('Unary profil. Server streaming: nieprawda, że klient wysyła kolejne fragmenty, serwer zwraca jeden wynik. '
      'Server streaming: serwer wysyła strumień logów. Client streaming: klient wysyła kolejne fragmenty, serwer zwraca jeden wynik. Bidirectional: czat.')
 assert _evaluate(t,txt)[0]==1
