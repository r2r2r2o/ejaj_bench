"""Regresja F0466: ts-utility-types — zestaw pól to DWA pola, nie jedno.

`Partial<Omit<User, 'id'>>` (createdAt zostaje w typie publicznym) dawało 1.0
przez required_any. Nowy: struktura 0.5 + pełny zestaw (Omit id+createdAt
albo równoważny Pick name+email) 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-utility-types")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_pominiecie_tylko_id_nie_przechodzi():
    assert _evaluate(TASK, "```ts\ntype UserPatch = Partial<Omit<User, 'id'>>;\n```")[0] < 2 / 3


def test_pominiecie_tylko_createdat_nie_przechodzi():
    assert _evaluate(TASK, "```ts\ntype UserPatch = Partial<Omit<User, 'createdAt'>>;\n```")[0] < 2 / 3


def test_pick_name_email_przechodzi():
    assert _evaluate(TASK, "```ts\ntype UserPatch = Partial<Pick<User, 'name' | 'email'>>;\n```")[0] == 1.0


def test_bez_partial_nie_przechodzi():
    assert _evaluate(TASK, "```ts\ntype UserPatch = Omit<User, 'id' | 'createdAt'>;\n```")[0] < 2 / 3
