"""Regresja F0475: ts-v-typ-znacznikowy — brand JEST podtypem string.

Przecięcie string & {brand} spełnia każdy człon, więc UserId przypisze się
do gołego napisu; to goły napis nie spełnia brandu. Stary wzorzec odwracał
kierunek; strażnik zbija odwróconą tezę do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-v-typ-znacznikowy")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_odwrocony_kierunek_nie_przechodzi():
    odp = ("Branded types (opaque): UserId = string & { brand }. Przecięcie sprawia, że UserId "
           "nie jest przypisywalny do OrderId ani do gołego napisu. Brand jest erased w kompilacji, "
           "więc trzeba rzutowania as UserId i walidacji w runtime.")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_poprawny_kierunek_przechodzi():
    odp = ("Branded (opaque): UserId = string & { __brand }. UserId nie pasuje do OrderId, ale jako "
           "podtyp przypisze się do string. Brand jest erased, więc tworzenie wymaga rzutowania "
           "as UserId, a dane sprawdza walidacja w runtime.")
    assert _evaluate(TASK, odp)[0] == 1.0


def test_wzorzec_nie_zawiera_blednej_tezy():
    assert "ani do gołego napisu" not in (TASK.solution or "")
