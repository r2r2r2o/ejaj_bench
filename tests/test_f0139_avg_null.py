import json
from pathlib import Path
from localbench.tasks import get_task
from localbench.quality import _evaluate

original=json.loads((Path(__file__).parent/'f0139_original_answer.json').read_text())

def test_original_reference_and_prompt():
 t=get_task('dane-h-suma-a-srednia-kontrolna')
 assert _evaluate(t,original)[0]==1
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

def test_alternative_and_contradictions():
 t=get_task('dane-h-suma-a-srednia-kontrolna')
 correct='AVG ignoruje NULL, COUNT(*) liczy wiersze, a COUNT(kwota) wartości. Sprawdź liczbę NULL i mianownik.'
 assert _evaluate(t,correct)[0]==1
 assert _evaluate(t,original+' AVG uwzględnia NULL.')[0]<2/3
 assert _evaluate(t,original+' COUNT(*) pomija NULL.')[0]<2/3
 assert _evaluate(t,'Obie sumy są równe, a średnia zmienia się bez zmiany mianownika.')[0]<2/3
