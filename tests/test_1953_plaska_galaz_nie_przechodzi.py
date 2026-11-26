"""test_1953_plaska_galaz_nie_przechodzi — wyodrębnione z tests/test_shard10_f0474_homomorphic.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-u-deep-readonly")


def test_plaska_galaz_nie_przechodzi():
    odp = ("DeepReadonly to typ mapowany: T extends (infer U)[] ? ReadonlyArray<DeepReadonly<U>> "
           ": T extends object ? { readonly [K in keyof T]: DeepReadonly<T[K]> } : T. "
           "Mapped type z keyof i readonly, rekurencja w głąb zagnieżdżonych pól. "
           "Krotki też obsłużone.")
    assert _evaluate(TASK, odp)[0] < 2 / 3

