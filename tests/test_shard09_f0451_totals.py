"""Regresja F0451: suma ORYGINAŁU to 180°, 360° to suma POPRAWKI.

_trap_angle liczył 180 LUB 360 jako „sumę" bez wiązania — „oryginał daje 360°"
dostawał 1.0. Teraz: 180° w kontekście oryginału; 360° bez 180° tnie wynik ×0,5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'logo-pulapka-kat'
PASS = 2 / 3


def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.expect or '')[0] == 1.0


def test_prompt_partial():
    t = get_task(KEY)
    assert _evaluate(t, t.prompt or '')[0] < PASS


def test_wrong_original_total_no_credit():
    wrong = ('Nie — program obraca się łącznie o 360 stopni, a kwadrat wymaga '
             'skrętu 90 stopni na bok.')
    assert _evaluate(get_task(KEY), wrong)[0] < PASS


def test_valid_without_360():
    valid = ('Nie — ten program po 4 bokach obróci się tylko o 180 stopni (4×45), '
             'a kwadrat wymaga skrętu 90 stopni na każdy bok.')
    assert _evaluate(get_task(KEY), valid)[0] == 1.0


def test_valid_full():
    valid = ('Nie — dany program daje tylko 180° zamiast 360°: kwadrat wymaga skrętu '
             '90° na bok, łącznie 360° w poprawionej wersji.')
    assert _evaluate(get_task(KEY), valid)[0] == 1.0
