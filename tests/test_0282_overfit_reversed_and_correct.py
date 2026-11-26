"""test_0282_overfit_reversed_and_correct — wyodrębnione z tests/test_audit_ml_leakage.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from pathlib import Path
import json

answers=json.loads((Path(__file__).parent/'f0270_f0271_original_answers.json').read_text())


def test_overfit_reversed_and_correct():
 t=get_task('ml-przeuczenie')
 assert _evaluate(t,answers['F0270'])[0]<2/3
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3
 correct='Przeuczenie to niski błąd na treningu i wysoki błąd na walidacji. Pomaga regularyzacja.'
 assert _evaluate(t,correct)[0]==1

