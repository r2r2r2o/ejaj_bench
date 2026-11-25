"""Regresja F0511: cs-h-struct-mutacja — prompt seeduje listę.

`new List<Point>()` nie ma elementów, więc list[0] rzuca wyjątek, a nie
ćwiczy kopii. Prompt seeduje jeden Point i stanowi mutowalność structu.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-h-struct-mutacja")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_prompt_seeduje_element():
    prompt = TASK.prompt or ""
    assert "new Point(1, 2)" in prompt and "mutowalna" in prompt


def test_klasyczna_odpowiedz_przechodzi():
    odp = ("Point to value type: list[0] zwraca kopię, więc zmiana ginie. Poprawnie: "
           "list[0] = nowa wartość (przypisanie przez indeks). Dla class list[0] zwraca "
           "referencję do tego samego obiektu — stąd pułapka tej samej składni.")
    assert _evaluate(TASK, odp)[0] == 1.0
