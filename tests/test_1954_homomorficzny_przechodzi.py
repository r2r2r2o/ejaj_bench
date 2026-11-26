"""test_1954_homomorficzny_przechodzi — wyodrębnione z tests/test_shard10_f0474_homomorphic.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-u-deep-readonly")


def test_homomorficzny_przechodzi():
    odp = ("DeepReadonly to homomorficzny typ mapowany: T extends Function ? T : T extends object "
           "? { readonly [K in keyof T]: DeepReadonly<T[K]> } : T. Mapowanie homomorficzne "
           "K in keyof T zachowuje krotki i tablice; rekurencja schodzi w zagnieżdżone pola "
           "z warunkiem stopu.")
    assert _evaluate(TASK, odp)[0] == 1.0

