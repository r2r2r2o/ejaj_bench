"""Próby zadań rezerwowych poprawionych po przeglądzie rozbieżności z sędzią LLM."""

import json

import pytest

from fixture_paths import FIXTURES
from localbench.tasks import build_user_prompt, get_task
from localbench.tasks._internal.core_extension_rezerwy import FALSE_CLAIMS, RUBRICS
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


def _cases(suffix=""):
    return json.loads((FIXTURES / f"core-extension-rezerwy{suffix}.json").read_text(encoding="utf-8"))


_CASES = _cases()
# Zestawy kontrolne pisał osobny agent z samych poleceń i wzorców, bez wglądu w gradery.
# Dołączono je po zmierzeniu wyniku i poprawkach. Obejmują też kartę 1157, która dostała nowe polecenie.
_CONTROL, _CONTROL_2 = _cases("-kontrola"), _cases("-kontrola2")
# Trzeci zestaw obejmuje też karty partii 1120–1194 z doprecyzowanym poleceniem.
_CONTROL_3 = _cases("-kontrola3")


def test_every_task_has_probes():
    assert set(_CASES) == set(RUBRICS)
    assert set(_CONTROL) == set(_CONTROL_2) == set(RUBRICS) | {"pl-h-aspekt"}
    assert set(_CONTROL) < set(_CONTROL_3)
    assert set(FALSE_CLAIMS) <= set(RUBRICS)


@pytest.mark.parametrize("key", _CASES)
def test_reference_and_prompt(key):
    task = get_task(key)
    score, detail = evaluate_response_b(task, reference_solution(task))
    assert score == 1, detail
    score, detail = evaluate_response_b(task, build_user_prompt(task))
    assert score == 0, detail


@pytest.mark.parametrize("key, correct, answer", [
    pytest.param(key, group == "poprawne", answer, id=f"{name}-{key}-{group}-{index}")
    for name, cases in (("autor", _CASES), ("kontrola", _CONTROL), ("kontrola2", _CONTROL_2), ("kontrola3", _CONTROL_3))
    for key, groups in cases.items()
    for group, answers in groups.items()
    for index, answer in enumerate(answers, 1)
])
def test_probes(key, correct, answer):
    score, detail = evaluate_response_b(get_task(key), answer)
    assert score == 1 if correct else score < 1, detail
