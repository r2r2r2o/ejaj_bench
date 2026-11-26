"""test_0056_original_routing_diagnosis — wyodrębnione z tests/test_audit_en_much_many.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from pathlib import Path
import json

cases=json.loads((Path(__file__).parent/'f0205_f0268_original_answers.json').read_text())


def test_original_routing_diagnosis():
 case=cases['F0205'][0];task=get_task(case['key'])
 assert _evaluate(task,case['answer'])[0]==1
 assert _evaluate(task,task.solution)[0]==1
 assert _evaluate(task,task.prompt)[0]<.5
 assert _evaluate(task,'Model może mieć problem z rozpoznaniem intencji. Dodaj router.')[0]<2/3

