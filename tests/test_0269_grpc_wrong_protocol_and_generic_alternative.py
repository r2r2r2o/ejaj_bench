"""test_0269_grpc_wrong_protocol_and_generic_alternative — wyodrębnione z tests/test_audit_kv_cache_grpc.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_grpc_wrong_protocol_and_generic_alternative():
 t=get_task('grpc-pulapka-http1')
 good='Natywny gRPC używa HTTP/2. Proxy z HTTP/1.1 psuje przekazywanie; skonfiguruj proxy obsługujące gRPC i HTTP/2 po obu stronach.'
 assert _evaluate(t,good)[0]==1
 assert _evaluate(t,good+' Natywny gRPC działa wyłącznie HTTP/1.1.')[0]<2/3
 assert _evaluate(t,good+' Włącz HTTP/1.1.')[0]<2/3

