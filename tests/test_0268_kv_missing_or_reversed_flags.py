"""test_0268_kv_missing_or_reversed_flags — wyodrębnione z tests/test_audit_kv_cache_grpc.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from pathlib import Path
import json

answers=json.loads((Path(__file__).parent/'f0203_original_answers.json').read_text())


def test_kv_missing_or_reversed_flags():
 t=get_task('llm-kv-cache')
 assert _evaluate(t,answers[t.key].replace('-ub','-u'))[0]<2/3
 assert _evaluate(t,answers[t.key]+' -ub oznacza logiczny batch.')[0]<2/3
 assert _evaluate(t,answers[t.key]+' -b jest fizycznym batch.')[0]<2/3

