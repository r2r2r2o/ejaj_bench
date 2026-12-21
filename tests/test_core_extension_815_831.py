"""Próby autora partii 815–831, oceniane publiczną ścieżką kanału B."""

import json

import pytest

from fixture_paths import FIXTURES
from localbench.sandbox import exec_policy
from localbench.tasks import build_user_prompt, get_task
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


_CONTROL = json.loads((FIXTURES / "core-extension-815-831-kontrola.json").read_text(encoding="utf-8"))
_CASES = json.loads((FIXTURES / "core-extension-815-831.json").read_text(encoding="utf-8"))


def _task(key):
    task = get_task(key)
    if task.kind == "code":
        policy = exec_policy()
        assert policy["mode"] == "isolated", policy["reason"]
    return task


@pytest.mark.parametrize("key", _CASES)
def test_reference_and_prompt(key):
    task = _task(key)
    answer = reference_solution(task)
    assert answer
    score, detail = evaluate_response_b(task, answer)
    assert score == 1, detail
    score, detail = evaluate_response_b(task, build_user_prompt(task))
    assert score == 0, detail


@pytest.mark.parametrize(
    "key, index, answer",
    [(key, index, answer) for key, cases in _CASES.items() for index, answer in enumerate(cases, 1)],
    ids=[f"{key}-{index}" for key, cases in _CASES.items() for index in range(1, len(cases) + 1)],
)
def test_author_probes(key, index, answer):
    """Dwa pierwsze przypadki są poprawne, pozostałe błędne."""
    task = _task(key)
    score, detail = evaluate_response_b(task, answer)
    if index <= 2:
        assert score == 1, detail
    elif task.kind == "code":
        assert score == 0, detail
    else:
        assert 0 <= score < 1, detail


@pytest.mark.parametrize(
    "key, correct, answer",
    [pytest.param(key, kind == "poprawne", answer, id=f"{key}-{kind}-{index}")
     for key, groups in _CONTROL.items() for kind, answers in groups.items()
     for index, answer in enumerate(answers, 1)],
)
def test_control_paraphrases(key, correct, answer):
    """Odpowiedzi pisane po rubrykach, dołączane po zmierzeniu wyniku na nieznanym zestawie."""
    score, detail = evaluate_response_b(get_task(key), answer)
    assert (score == 1) == correct, detail


@pytest.mark.parametrize(
    "key, answer, expected",
    [
        ("wiedza-v-wielkie-liczby", "DŁUGA: 12, KRÓTKA: 9.", 2 / 3),
        ("wiedza-v-wielkie-liczby", "DŁUGA: 12, KRÓTKA: 10. Amerykański billion to nasz miliard.", 2 / 3),
        ("wiedza-v-wielkie-liczby",
         "W skali długiej bilion ma 12 zer, a w krótkiej ma 9 zer. Billion to po polsku miliard.", 1),
        ("wiedza-v-wielkie-liczby",
         "DŁUGA: 12, KRÓTKA: 9. Pomyłki wynikają z mylenia skali długiej (bilion = 10¹²) "
         "ze skalą krótką (billion = 10⁹).", 1),
        ("blad-kotwica-wyplaty", "3900 zł", 1),
        ("blad-kotwica-wyplaty", "Wynik: 143. Liczba 3900 jest błędna.", 0),
        ("blad-kotwica-wyplaty", "Pierwszy i trzeci razem: 10 350 − 3000 = 7350 zł. Trzeci: 7350 − 3450 = 3900 zł.", 1),
        ("blad-kotwica-wyplaty", "Trzeciemu zostaje 10 350 − 6450, czyli 3900 zł, o 900 zł więcej niż drugiemu.", 1),
        ("blad-kotwica-wyplaty", "Pierwszy i trzeci razem: 7350 zł. Trzeci: 7350 zł.", 0),
    ],
)
def test_independent_criteria(key, answer, expected):
    score, detail = evaluate_response_b(get_task(key), answer)
    assert score == pytest.approx(expected), detail
