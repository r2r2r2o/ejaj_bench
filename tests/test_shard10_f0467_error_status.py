"""Regresja F0467: ts-async-error — błąd musi nieść kod statusu.

`throw new Error('fetch failed')` + json() dawało 1.0, bo required_any
traktowało res.status i .json() jako zamienniki. Nowy wymaga obu, a throw
bez statusu w pobliżu tnie do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-async-error")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_blad_bez_statusu_nie_przechodzi():
    odp = ("```ts\nexport async function fetchJson<T>(url: string): Promise<T> {\n"
           "  const res = await fetch(url);\n  if (!res.ok) {\n"
           "    throw new Error('fetch failed');\n  }\n"
           "  return (await res.json()) as T;\n}\n```")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_status_w_szablonie_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_status_w_konkatenacji_przechodzi():
    odp = ("```ts\nexport async function fetchJson<T>(url: string): Promise<T> {\n"
           "  const res = await fetch(url);\n"
           "  if (!res.ok) throw new Error('HTTP ' + res.status);\n"
           "  return (await res.json()) as T;\n}\n```")
    assert _evaluate(TASK, odp)[0] == 1.0


def test_bez_json_nie_przechodzi():
    odp = ("```ts\nexport async function fetchJson<T>(url: string): Promise<T> {\n"
           "  const res = await fetch(url);\n"
           "  if (!res.ok) throw new Error(`HTTP ${res.status}`);\n"
           "  return {} as T;\n}\n```")
    assert _evaluate(TASK, odp)[0] < 2 / 3
