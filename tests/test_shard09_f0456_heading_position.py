"""Regresja F0456: powrót kierunku ≠ domknięcie pozycji.

- kat-zewnetrzny: sama suma 360° zwraca kierunek; domknięcie wymaga równych boków
  (przy jednym dłuższym kierunek wraca, kontur nie). Prompt doprecyzowany.
- grubosc-piora: uniwersalna „reguła 360°" fałszywa (out-and-back: 180° i domknięcie;
  12×30 z dłuższym bokiem: 360° bez domknięcia). Position-only zdaje; kanoniczna
  fałszywa regułka to błędna teza.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

PASS = 2 / 3


def test_angle_reference_full_credit():
    t = get_task('logo-h-kat-zewnetrzny')
    assert _evaluate(t, t.solution or '')[0] == 1.0


def test_angle_prompt_partial():
    t = get_task('logo-h-kat-zewnetrzny')
    assert _evaluate(t, t.prompt or '')[0] < PASS


def test_angle_valid_distinction():
    valid = ('Dwunastokąt foremny, 12 boków; suma skrętów 360°, pełny obrót; żółw wraca '
             'do punktu startu, kontur zamknięty; skręt 30° to kąt zewnętrzny. Sama suma '
             '360 gwarantuje tylko powrót kierunku — domknięcie pozycji wymaga równych '
             'boków, przy jednym dłuższym boku figura by się nie zamknęła.')
    assert _evaluate(get_task('logo-h-kat-zewnetrzny'), valid)[0] == 1.0


def test_pen_reference_full_credit():
    t = get_task('logo-h-grubosc-piora')
    assert _evaluate(t, t.solution or '')[0] == 1.0


def test_pen_prompt_partial():
    t = get_task('logo-h-grubosc-piora')
    assert _evaluate(t, t.prompt or '')[0] < PASS


def test_pen_position_only_full_credit():
    valid = ('Grubość pióra (setpensize) nie zmienia toru żółwia ani pozycji końcowej — '
             'pozycja zależy od sumy wektorów kroków, a nie od wyglądu linii.')
    assert _evaluate(get_task('logo-h-grubosc-piora'), valid)[0] == 1.0


def test_pen_false_360_rule_no_credit():
    wrong = ('Grubość nie zmienia toru. Reguła domknięcia: suma kątów musi być '
             'wielokrotnością 360 stopni, dopiero wtedy kierunek wraca.')
    assert _evaluate(get_task('logo-h-grubosc-piora'), wrong)[0] < PASS
