"""test_1546_f0360_naprawia_not_prawo — wyodrębnione z tests/test_shard08_prompt_guards_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_f0360_naprawia_not_prawo():
    t = get_task("bash-v-set-e")
    assert _evaluate(t, "Trzeba naprawić skrypt z pipefail i potokiem while if.")[0] <= 0.5

