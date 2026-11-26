"""test_0073_original_reference_and_correct_cardinalities — wyodrębnione z tests/test_audit_grpc_streaming.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from pathlib import Path
import json

answer=json.loads((Path(__file__).parent/'f0221_original_answer.json').read_text())


def test_original_reference_and_correct_cardinalities():
 t=get_task('grpc-rodzaje-wywolan')
 assert _evaluate(t,answer)[0]<2/3
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3
 correct='Unary: jedno żądanie i odpowiedź, np. profil. Server streaming: klient wysyła jedno zapytanie, serwer wysyła strumień logów. Client streaming: klient wysyła kolejne fragmenty pliku, serwer zwraca jeden wynik uploadu. Bidirectional: czat.'
 assert _evaluate(t,correct)[0]==1

