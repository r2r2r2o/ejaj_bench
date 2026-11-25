"""Regresja F0450: kontrakt Logo — definicja + jawne wywołanie + geometria.

- `logo-procedura`: goły kwadrat bez `to square` i definicja bez wywołania → 1.0;
  brak testu parametryzacji (sztywny bok 50 przechodził).
- `logo-rekurencja`: atrapa `to x :n` + prosta linia tam-i-z-powrotem → 1.0.
- `logo-zmienna`: ciągły romb 60 i `make` bez użycia :n → 1.0.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task


def test_proc_reference_full_credit():
    t = get_task('logo-procedura')
    assert _evaluate(t, t.solution or '')[0] == 1.0


def test_proc_without_definition_zero():
    assert _evaluate(get_task('logo-procedura'), 'repeat 4 [ fd 50 rt 90 ]')[0] == 0.0


def test_proc_without_call_zero():
    assert _evaluate(get_task('logo-procedura'),
                     'to square :n\n repeat 4 [ fd :n rt 90 ]\nend')[0] == 0.0


def test_proc_fixed_side_zero():
    assert _evaluate(get_task('logo-procedura'),
                     'to square :n\n repeat 4 [ fd 50 rt 90 ]\nend\nsquare 50')[0] == 0.0


def test_tree_reference_full_credit():
    t = get_task('logo-rekurencja')
    assert _evaluate(t, t.solution or '')[0] == 1.0


def test_tree_straight_line_zero():
    linia = ('to atrapa :n\n fd :n\nend\nmake "n 10\n'
             'rt 55 repeat 3 [ fd 10 ] repeat 3 [ bk 10 ]')
    assert _evaluate(get_task('logo-rekurencja'), linia)[0] == 0.0


def test_var_reference_full_credit():
    t = get_task('logo-zmienna')
    assert _evaluate(t, t.solution or '')[0] == 1.0


def test_var_rhombus_zero():
    assert _evaluate(get_task('logo-zmienna'),
                     'make "n 60\nrepeat 2 [ fd :n rt 60 fd :n rt 120 ]')[0] == 0.0


def test_var_make_without_use_zero():
    assert _evaluate(get_task('logo-zmienna'),
                     'make "n 60\nrepeat 4 [ fd 60 rt 90 ]')[0] == 0.0


def test_var_mixed_side_zero():
    assert _evaluate(get_task('logo-zmienna'),
                     'make "n 60\nfd :n rt 90 fd 60 rt 90 fd :n rt 90 fd 60 rt 90')[0] == 0.0
