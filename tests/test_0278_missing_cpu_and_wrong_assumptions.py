"""test_0278_missing_cpu_and_wrong_assumptions — wyodrębnione z tests/test_audit_llm_moe.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from pathlib import Path
import json

answers=json.loads((Path(__file__).parent/'f0203_original_answers.json').read_text())


def test_missing_cpu_and_wrong_assumptions():
 t=get_task('llm-moe')
 assert _evaluate(t,answers[t.key].replace('RAM CPU','GPU'))[0]<2/3
 assert _evaluate(t,answers[t.key]+' Wszyscy eksperci są aktywni.')[0]<2/3

