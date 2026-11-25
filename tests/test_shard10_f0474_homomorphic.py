"""Regresja F0474: ts-u-deep-readonly — szkielet HOMOMORFICZNY.

Gałąź `(infer U)[] ? ReadonlyArray<U>` gubi krotki: mutable [string, number]
pasuje z U = string | number i zwraca płaską tablicę unii (pozycje i długość
przepadają). Mapowanie `K in keyof T` zachowuje krotki z natury języka;
strażnik zbija płaską gałąź do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-u-deep-readonly")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_plaska_galaz_nie_przechodzi():
    odp = ("DeepReadonly to typ mapowany: T extends (infer U)[] ? ReadonlyArray<DeepReadonly<U>> "
           ": T extends object ? { readonly [K in keyof T]: DeepReadonly<T[K]> } : T. "
           "Mapped type z keyof i readonly, rekurencja w głąb zagnieżdżonych pól. "
           "Krotki też obsłużone.")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_homomorficzny_przechodzi():
    odp = ("DeepReadonly to homomorficzny typ mapowany: T extends Function ? T : T extends object "
           "? { readonly [K in keyof T]: DeepReadonly<T[K]> } : T. Mapowanie homomorficzne "
           "K in keyof T zachowuje krotki i tablice; rekurencja schodzi w zagnieżdżone pola "
           "z warunkiem stopu.")
    assert _evaluate(TASK, odp)[0] == 1.0


def test_wzorzec_mowi_o_homomorficznosci():
    assert "homomorficz" in (TASK.solution or "").lower()
