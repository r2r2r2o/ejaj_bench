"""test_1589_unit_conventions_are_explicit — wyodrębnione z tests/test_shard08_structured.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_unit_conventions_are_explicit():
 t=get_task('basic-jednostki')
 assert 'SI' in t.prompt and 'KiB' in t.prompt
 assert _evaluate(t,'1) 1000 m, 2) 3600 s, 3) 1000 B')[0]==1
 assert _evaluate(t,'1) 1000 m, 2) 3600 s, 3) 1024 B')[0]<1

