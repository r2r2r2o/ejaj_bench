"""test_0271_kv_bag_of_words — wyodrębnione z tests/test_audit_kv_cache_grpc.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_kv_bag_of_words():
 t=get_task('llm-kv-cache')
 assert _evaluate(t,'KV cache klucze wartości. Prefill równolegle; decode po jednym. -fa pamięć. -b -ub batch.')[0] < 2/3

