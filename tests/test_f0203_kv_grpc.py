import json
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
answers=json.loads((Path(__file__).parent/'f0203_original_answers.json').read_text())

@pytest.mark.parametrize('key',['llm-kv-cache','grpc-pulapka-http1'])
def test_original_reference_and_prompt(key):
 t=get_task(key)
 assert _evaluate(t,answers[key])[0]==1
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

def test_kv_missing_or_reversed_flags():
 t=get_task('llm-kv-cache')
 assert _evaluate(t,answers[t.key].replace('-ub','-u'))[0]<2/3
 assert _evaluate(t,answers[t.key]+' -ub oznacza logiczny batch.')[0]<2/3
 assert _evaluate(t,answers[t.key]+' -b jest fizycznym batch.')[0]<2/3

def test_grpc_wrong_protocol_and_generic_alternative():
 t=get_task('grpc-pulapka-http1')
 good='Natywny gRPC używa HTTP/2. Proxy z HTTP/1.1 psuje przekazywanie; skonfiguruj proxy obsługujące gRPC i HTTP/2 po obu stronach.'
 assert _evaluate(t,good)[0]==1
 assert _evaluate(t,good+' Natywny gRPC działa wyłącznie HTTP/1.1.')[0]<2/3
 assert _evaluate(t,good+' Włącz HTTP/1.1.')[0]<2/3

def test_grpc_explicitly_denies_connection():
 t=get_task('grpc-pulapka-http1')
 assert _evaluate(t,'HTTP/2 proxy włącz. To nie ma żadnego związku z gRPC.')[0] < 2/3

def test_kv_bag_of_words():
 t=get_task('llm-kv-cache')
 assert _evaluate(t,'KV cache klucze wartości. Prefill równolegle; decode po jednym. -fa pamięć. -b -ub batch.')[0] < 2/3
