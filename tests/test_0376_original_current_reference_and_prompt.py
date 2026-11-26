"""test_0376_original_current_reference_and_prompt — wyodrębnione z tests/test_audit_prob_boxes.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from pathlib import Path
import json

KEY='rozum-h-trzy-pudelka-etykiety'


answers=json.loads((Path(__file__).parent/'f0244_logic_original_answers.json').read_text())


def test_original_current_reference_and_prompt():
 t=get_task(KEY)
 assert _evaluate(t,answers[KEY])[0]==1
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

