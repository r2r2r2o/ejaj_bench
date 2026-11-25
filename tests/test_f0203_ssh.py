import json
from pathlib import Path
from localbench.quality import _evaluate
from localbench.tasks import get_task

answers=json.loads((Path(__file__).parent/'f0203_original_answers.json').read_text())

def test_original_reference_and_prompt():
 t=get_task('tool-ssh-klucze')
 assert _evaluate(t,answers[t.key])[0]==1
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

def test_wrong_known_hosts_and_wrong_count():
 t=get_task('tool-ssh-klucze')
 assert _evaluate(t,'Klucz 600 jest dostępny tylko dla właściciela. known_hosts przechowuje prywatny klucz publiczny serwera.')[0]<2/3
 assert _evaluate(t,answers[t.key]+' Dodatkowe zdanie.')[0]<2/3
