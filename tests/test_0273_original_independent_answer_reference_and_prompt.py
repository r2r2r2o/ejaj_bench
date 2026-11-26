"""test_0273_original_independent_answer_reference_and_prompt — wyodrębnione z tests/test_audit_llm_embeddings.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from pathlib import Path
import json

answers=json.loads((Path(__file__).parent/'f0203_original_answers.json').read_text())


def test_original_independent_answer_reference_and_prompt():
 t=get_task('llm-embeddingi')
 assert _evaluate(t,answers['llm-embeddingi'])[0]==1
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

