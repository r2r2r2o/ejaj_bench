"""test_1457_signed_temperature_with_space — wyodrębnione z tests/test_shard08_false_positive_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_signed_temperature_with_space():
 a='735,5 W; 1024 B binarnie; - 273,15 °C'
 assert _evaluate(get_task('wiedza-h-przeliczniki'),a)[0]==1

