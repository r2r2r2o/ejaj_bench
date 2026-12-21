"""Próby autora partii 765–814, oceniane publiczną ścieżką kanału B."""

import json

import pytest

from fixture_paths import FIXTURES
from localbench.sandbox import exec_policy
from localbench.tasks import build_user_prompt, get_task
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


_FIXTURE = FIXTURES / "core-extension-765-814.json"
_CASES = json.loads(_FIXTURE.read_text(encoding="utf-8"))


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
    task = _task(key)
    score, detail = evaluate_response_b(task, answer)
    if index <= 2:
        assert score == 1, detail
    elif task.kind == "code":
        assert score == 0, detail
    else:
        assert 0 <= score < 1, detail


@pytest.mark.parametrize(
    "key, answer, expected",
    [
        ("fil-h-quine", "Hipotezy są empirycznie równoważne.", 1 / 2),
        ("dane-pulapka-simpson", "Łagodni: X\nCiężcy: Y\nŁącznie: Y\nSimpson: tak.", 3 / 4),
        ("prob-v-korelacja-trzech-zmiennych", "Minimum to 0, maksimum to 36.", 1 / 2),
        ("wiedza-h-rok-przestepny-wiek", "Pięć razy, w latach przestępnych.", 1 / 2),
        ("wiedza-h-skala-log", "Różnica 30 dB odpowiada 1000 razy większemu natężeniu.", 1 / 2),
    ],
)
def test_independent_criteria(key, answer, expected):
    score, detail = evaluate_response_b(get_task(key), answer)
    assert score == pytest.approx(expected), detail


@pytest.mark.parametrize("counts,expected", [("1024 zamiast 512", 1), ("2048 zamiast 1024", 3 / 4)])
def test_bit_counts_and_grouped_powers(counts, expected):
    task = get_task("wiedza-u-pierwiastek")
    answer = (
        "a) 32 mln s.\n"
        f"b) Dwa razy: {counts}.\n"
        r"c) \(2^{10}=1024,\; 2^{20}=1024^2=1,048,576,\; 2^{30}=1024^3=1,073,741,824\)." "\n"
        "d) 1024 jest bliskie 1000, ale kibi to 1024, a kilo to 1000."
    )
    score, detail = evaluate_response_b(task, answer)
    assert score == expected, detail
