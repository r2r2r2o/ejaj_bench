import json
from pathlib import Path
from localbench.quality import _evaluate
from localbench.tasks import get_task

old=json.loads((Path(__file__).parent/'f0116_original_answer.json').read_text())

def test_original_old_and_current_reference():
 t=get_task('java-u-rownolegly-strumien')
 assert _evaluate(t,old)[0]<2/3
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

def test_denial_not_counted_as_wrong():
 t=get_task('java-u-rownolegly-strumien')
 answer=t.solution+' Nie jest prawdą, że równoległy potok domyślnie nie zachowuje kolejności.'
 assert _evaluate(t,answer)[0]==1
