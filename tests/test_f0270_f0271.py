"""Celowane regresje oryginalnych ustaleń i przykładów pozytywnych."""
import json
from pathlib import Path
from localbench.quality import _evaluate
from localbench.tasks import get_task

answers=json.loads((Path(__file__).parent/'f0270_f0271_original_answers.json').read_text())

def test_overfit_reversed_and_correct():
 t=get_task('ml-przeuczenie')
 assert _evaluate(t,answers['F0270'])[0]<2/3
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3
 correct='Przeuczenie to niski błąd na treningu i wysoki błąd na walidacji. Pomaga regularyzacja.'
 assert _evaluate(t,correct)[0]==1

def test_two_data_causes():
 t=get_task('ml-pulapka-wyciek-danych')
 assert _evaluate(t,answers['F0271'])[0]<2/3
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3
 valid='Wyciek danych z treningu do walidacji oraz przesunięcie rozkładu danych produkcyjnych względem treningu.'
 assert _evaluate(t,valid)[0]>=2/3
