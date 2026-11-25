"""Regresja F0469: ts-strict-null — nazwa parametru dowolna (backreferencja).

Poprawne `who` zamiast `name` traciło punkty (0.8), bo regex oczekiwał
literalnie `name`. Nowy parsuje nazwę parametru opcjonalnego i wymaga
obsługi nulla z TĄ nazwą; jawny `!` (prompt zakazuje) daje 0.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-strict-null")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_parametr_who_przechodzi():
    odp = ("```ts\nexport function greet(who?: string): string {\n"
           "  return `Cześć, ${who ?? 'gościu'}!`;\n}\n```")
    assert _evaluate(TASK, odp)[0] == 1.0


def test_obsługa_if_przechodzi():
    odp = ("```ts\nexport function greet(who?: string): string {\n"
           "  if (!who) return 'Cześć!';\n  return `Cześć, ${who}!`;\n}\n```")
    assert _evaluate(TASK, odp)[0] == 1.0


def test_jawny_wykrzyknik_daje_zero():
    odp = ("```ts\nexport function greet(name?: string): string {\n"
           "  return 'Hi ' + name!.toUpperCase();\n}\n```")
    assert _evaluate(TASK, odp)[0] == 0.0


def test_brak_opcjonalnosci_nie_przechodzi():
    odp = ("```ts\nexport function greet(name: string): string {\n"
           "  return `Cześć, ${name}!`;\n}\n```")
    assert _evaluate(TASK, odp)[0] < 2 / 3
