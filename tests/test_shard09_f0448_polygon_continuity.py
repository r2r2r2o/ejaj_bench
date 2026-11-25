"""Regresja F0448: wielokąt Logo musi być CIĄGŁY, nie tylko domknięty na końcach.

Przesunięty bok (dwie przerwy pen-up) zachowywał długości, domknięcie końcówek
i kąty między niepołączonymi wektorami → 1.0. Teraz: incydencja kolejnych boków.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEYS = ['logo-kwadrat', 'logo-trojkat', 'logo-gwiazda', 'logo-szesciokat']
DISCONNECTED = '```logo\nfd 100 rt 90 pu fd 50 pd fd 100 rt 90 fd 100 rt 90 pu fd 50 pd fd 100\n```'


def test_references_full_credit():
    for key in KEYS:
        t = get_task(key)
        assert _evaluate(t, t.solution or '')[0] == 1.0, key


def test_disconnected_square_zero():
    # 4 boki po 100, kąty 90°, koniec = początek — ale dwie przerwy po 50.
    assert _evaluate(get_task('logo-kwadrat'), DISCONNECTED)[0] == 0.0
