"""test_0377_bad_branch_and_missing_symmetry — wyodrębnione z tests/test_audit_prob_boxes.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from pathlib import Path
import json

KEY='rozum-h-trzy-pudelka-etykiety'


answers=json.loads((Path(__file__).parent/'f0244_logic_original_answers.json').read_text())


def test_bad_branch_and_missing_symmetry():
 t=get_task(KEY);answer=answers[KEY]
 assert _evaluate(t,answer.replace('Jabłko oznacza same jabłka','Jabłko oznacza same gruszki'))[0]<2/3
 assert _evaluate(t,answer.replace('pudełko gruszki ma wtedy mieszankę','pudełko gruszki ma wtedy same gruszki'))[0]<2/3
 assert _evaluate(t,answer.split('Dla wylosowanej')[0])[0]<2/3

