"""test_0270_grpc_explicitly_denies_connection — wyodrębnione z tests/test_audit_kv_cache_grpc.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_grpc_explicitly_denies_connection():
 t=get_task('grpc-pulapka-http1')
 assert _evaluate(t,'HTTP/2 proxy włącz. To nie ma żadnego związku z gRPC.')[0] < 2/3

