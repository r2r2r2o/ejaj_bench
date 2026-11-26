"""test_1938_lancuch_if_przechodzi — wyodrębnione z tests/test_shard10_f0471_if_chain.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-h-wyczerpujaca-unia")


def test_lancuch_if_przechodzi():
    odp = ("Łańcuch if-else: if (s.kind === 'a') {...} else if (s.kind === 'b') {...} "
           "else if (s.kind === 'c') {...} else { assertNever(s); }. W ostatnim else typ "
           "zawęża się do never, więc gdy dojdzie czwarty wariant, kompilator zgłosi "
           "błąd kompilacji.")
    assert _evaluate(TASK, odp)[0] == 1.0

