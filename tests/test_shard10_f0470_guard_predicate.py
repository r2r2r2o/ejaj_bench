"""Regresja F0470: ts-type-guard — every musi testować stringi.

Predykat deklarowany `x is string[]`, a testujący `typeof v === 'number'`,
dawał 1.0 (regeksy widziały tylko sygnaturę + isArray + every). Nowy wymaga
testu typeof-==='string'; jego brak albo brak Array.isArray tnie do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-type-guard")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_test_liczb_nie_przechodzi():
    odp = ("```ts\nexport function isStringArray(x: unknown): x is string[] {\n"
           "  return Array.isArray(x) && x.every((v) => typeof v === 'number');\n}\n```")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_brak_isarray_nie_przechodzi():
    odp = ("```ts\nexport function isStringArray(x: unknown): x is string[] {\n"
           "  return (x as unknown[]).every((v) => typeof v === 'string');\n}\n```")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_podwojne_cudzyslowy_przechodza():
    odp = ("```ts\nexport function isStringArray(x: unknown): x is string[] {\n"
           '  return Array.isArray(x) && x.every((v) => typeof v === "string");\n}\n```')
    assert _evaluate(TASK, odp)[0] == 1.0


def test_test_w_komentarzu_nie_wystarcza():
    odp = ("```ts\nexport function isStringArray(x: unknown): x is string[] {\n"
           "  // typeof v === 'string'\n  return Array.isArray(x) && x.every(Boolean);\n}\n```")
    assert _evaluate(TASK, odp)[0] < 2 / 3
