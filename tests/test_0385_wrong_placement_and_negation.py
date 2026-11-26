"""test_0385_wrong_placement_and_negation — wyodrębnione z tests/test_audit_regex_flags.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from pathlib import Path
import json

answers=json.loads((Path(__file__).parent/'f0203_original_answers.json').read_text())


def test_wrong_placement_and_negation():
 t=get_task('rx-flagi')
 wrong=answers['rx-flagi'].replace('MULTILINE','TEMP').replace('DOTALL','MULTILINE').replace('TEMP','DOTALL')
 assert _evaluate(t,wrong)[0]<2/3
 assert _evaluate(t,answers['rx-flagi'].replace('IGNORECASE pomija','IGNORECASE nie pomija'))[0]<2/3

