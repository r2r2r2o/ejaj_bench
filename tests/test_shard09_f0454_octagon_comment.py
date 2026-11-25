"""Regresja F0454: komentarz ośmiokąta — skręt to 45°, nie 135°.

135° to kąt wewnętrzny; grader liczył literał 45 z kodu jako dowód komentarza,
a komentarz „skręt to 135°" dawał 1.0. Nowy _octagon: linia `;` z 45 w kontekście
skrętu; 135 jako wartość skrętu tnie ×0,5. Kierunek rt/lt dowolny.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'logo-h-wielokat-wewnetrzny'
PASS = 2 / 3
CODE = 'to osmiokat :bok\n repeat 8 [fd :bok rt 45]\nend\n'


def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0


def test_prompt_zero():
    t = get_task(KEY)
    assert _evaluate(t, t.prompt or '')[0] == 0.0


def test_wrong_comment_135_no_credit():
    assert _evaluate(get_task(KEY), CODE + '; Kąt skrętu żółwia to 135 stopni.')[0] < PASS
    assert _evaluate(get_task(KEY), CODE + '; żółw skręca o 135 stopni.')[0] < PASS


def test_valid_lt_direction():
    valid = ('to osmiokat :bok\n repeat 8 [fd :bok lt 45]\nend\n'
             '; wewnętrzny 135, więc skręt lt o 45.')
    assert _evaluate(get_task(KEY), valid)[0] == 1.0
