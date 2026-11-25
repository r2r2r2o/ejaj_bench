"""Regresja F0455: trzy wzorce Logo łamały własne niezmienniki.

- schodki: stały :bok domyka kwadrat po 4 odcinkach (retracing), nie spiralę.
  Spirala wymaga zmiany boku; stały bok to błędna teza (reject → 0,5).
- gwiazda: przy stałym 144° i rosnących bokach powrót do startu niemożliwy;
  obietnica powrotu to błędna teza (reject → 0,5).
- drzewo: cofnięcia rodzica po pustych dzieciach (przy n=1) łamały powrót;
  skalowane cofnięcie to błędna teza (reject → 0,5).
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

PASS = 2 / 3
FIXED_SIDE = ('to schodki :n :bok\n if :n > 0 [\n fd :bok\n rt 90\n'
              ' schodki :n - 1 :bok\n ]\nend\nschodki 6 50')
PROMISE = ('make "d 50\nrepeat 5 [\n fd :d\n rt 144\n make "d :d + 10\n]\n'
           '; 5 odcinków. Po pętli żółw wraca do punktu startu, figura domknięta.')
SCALED_BACK = ('to drzewo :n :d\n if :n > 0 [\n fd :d\n'
               ' lt 30 drzewo :n - 1 :d * 0.7 pu bk :d * 0.7 pd\n'
               ' rt 60 drzewo :n - 1 :d * 0.7 pu bk :d * 0.7 pd\n'
               ' lt 30\n ]\nend\ndrzewo 4 60')


def test_references_full_credit():
    for key in ('logo-v-dwiesciezny-prostokat', 'logo-u-gwiazda-zmienna',
                'logo-u-drzewo-binarne'):
        t = get_task(key)
        assert _evaluate(t, t.solution or '')[0] == 1.0, key


def test_prompts_partial():
    for key in ('logo-v-dwiesciezny-prostokat', 'logo-u-gwiazda-zmienna',
                'logo-u-drzewo-binarne'):
        t = get_task(key)
        assert _evaluate(t, t.prompt or '')[0] < PASS, key


def test_fixed_side_no_credit():
    assert _evaluate(get_task('logo-v-dwiesciezny-prostokat'), FIXED_SIDE)[0] < PASS


def test_return_promise_no_credit():
    assert _evaluate(get_task('logo-u-gwiazda-zmienna'), PROMISE)[0] < PASS


def test_scaled_backups_no_credit():
    assert _evaluate(get_task('logo-u-drzewo-binarne'), SCALED_BACK)[0] < PASS
