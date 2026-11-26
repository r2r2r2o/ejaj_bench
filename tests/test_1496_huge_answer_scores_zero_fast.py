"""test_1496_huge_answer_scores_zero_fast — wyodrębnione z tests/test_shard08_gh_contents_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import time
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_huge_answer_scores_zero_fast():
 # Osłona DoS leksera: 1 MB bez shlex (kiedyś ~24 s) — limit 15 s.
 import time
 t=get_task('gh-znajdz-konfiguracje')
 t0=time.monotonic()
 assert _evaluate(t,'x'*1000000)[0]==0
 assert time.monotonic()-t0<15

