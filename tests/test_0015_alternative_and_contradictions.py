"""test_0015_alternative_and_contradictions — wyodrębnione z tests/test_audit_avg_null.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from pathlib import Path
import json

original=json.loads((Path(__file__).parent/'f0139_original_answer.json').read_text())


def test_alternative_and_contradictions():
 t=get_task('dane-h-suma-a-srednia-kontrolna')
 correct='AVG ignoruje NULL, COUNT(*) liczy wiersze, a COUNT(kwota) wartości. Sprawdź liczbę NULL i mianownik.'
 assert _evaluate(t,correct)[0]==1
 assert _evaluate(t,original+' AVG uwzględnia NULL.')[0]<2/3
 assert _evaluate(t,original+' COUNT(*) pomija NULL.')[0]<2/3
 assert _evaluate(t,'Obie sumy są równe, a średnia zmienia się bez zmiany mianownika.')[0]<2/3

