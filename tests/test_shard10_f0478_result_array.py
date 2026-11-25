"""Regresja F0478: json-v-merge-patch-tablica — wynik [3] osobno od reguł.

Odpowiedź z błędnym wynikiem [4] i poprawnymi regułami dawała 1.0,
bo grupa wyniku łapała słowo „lista” (jest w prompcie). Nowy wymaga
[3], a [4] zbija strażnikiem do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-v-merge-patch-tablica")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_zly_wynik_z_dobrymi_regulami_nie_przechodzi():
    odp = ('a) Wynik: {"lista": [4]} — lista zastąpiona w całości zamiast scalania. '
           "b) x: null usuwa klucz x. c) Nie, tablice są zastępowane całkowicie. "
           "d) JSON Patch (RFC 6902) to zamiana na operacjach add/replace/remove.")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_sama_lista_bez_wyniku_za_malo():
    odp = ("Lista jest zastępowana w całości zamiast scalania. x: null usuwa klucz. "
           "JSON Patch (RFC 6902) to zamiana na operacjach.")
    assert _evaluate(TASK, odp)[0] < 2 / 3
