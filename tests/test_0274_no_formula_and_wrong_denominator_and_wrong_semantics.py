"""test_0274_no_formula_and_wrong_denominator_and_wrong_semantics — wyodrębnione z tests/test_audit_llm_embeddings.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from pathlib import Path
import json

answers=json.loads((Path(__file__).parent/'f0203_original_answers.json').read_text())


def test_no_formula_and_wrong_denominator_and_wrong_semantics():
 t=get_task('llm-embeddingi')
 assert _evaluate(t,t.solution.split('cos(a,b)')[0])[0]<2/3
 answer=answers['llm-embeddingi']
 assert _evaluate(t,answer.replace('||a||·||b||','||a||+||b||'))[0]<2/3
 assert _evaluate(t,answer+' Kosinus jest wrażliwy na skalę.')[0]<2/3

