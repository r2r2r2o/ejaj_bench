"""test_0267_original_reference_and_prompt — wyodrębnione z tests/test_audit_kv_cache_grpc.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

answers=json.loads((Path(__file__).parent/'f0203_original_answers.json').read_text())


@pytest.mark.parametrize('key',['llm-kv-cache','grpc-pulapka-http1'])
def test_original_reference_and_prompt(key):
 t=get_task(key)
 assert _evaluate(t,answers[key])[0]==1
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

