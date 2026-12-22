"""Próby autora partii 860–909, oceniane publiczną ścieżką kanału B."""

import json

import pytest

from fixture_paths import FIXTURES
from localbench.logo import run_logo
from localbench.sandbox import exec_policy
from localbench.tasks import build_user_prompt, get_task
from localbench.tasks._internal.core_extension_860_909 import NATIVE_CHECKS, RUBRICS
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


_CASES = json.loads((FIXTURES / "core-extension-860-909.json").read_text(encoding="utf-8"))
# Odpowiedzi pisane po graderach, dołączone po zmierzeniu wyniku na nieznanym zestawie.
_CONTROL = json.loads((FIXTURES / "core-extension-860-909-kontrola.json").read_text(encoding="utf-8"))
# Karty z niezmienionym graderem albo ze zmienionymi próbami wykonawczymi.
_OTHER = {"basic-token", "logo-kreski", "csv-agregacja"}


def _marks(key):
    """C i C++ wymagają kompilatora, więc idą w przebiegu `toolchain`."""
    return [pytest.mark.toolchain] if key in NATIVE_CHECKS else []


def _score(key, answer):
    task = get_task(key)
    if task.kind in ("code", "c", "cpp"):
        policy = exec_policy()
        assert policy["mode"] == "isolated", policy["reason"]
    return evaluate_response_b(task, answer)


def test_every_card_has_probes_and_a_grader():
    assert set(_CASES) == set(_CONTROL) == set(NATIVE_CHECKS) | set(RUBRICS) | _OTHER
    assert len(_CASES) == 50


@pytest.mark.parametrize("key", [pytest.param(key, marks=_marks(key)) for key in _CASES])
def test_reference_and_prompt(key):
    task = get_task(key)
    score, detail = _score(key, reference_solution(task))
    assert score == 1, detail
    score, detail = _score(key, build_user_prompt(task))
    assert score == 0, detail


@pytest.mark.parametrize(
    "key, correct, answer",
    [pytest.param(key, kind == "poprawne", answer, marks=_marks(key), id=f"{name}-{key}-{kind}-{index}")
     for name, source in (("autor", _CASES), ("kontrola", _CONTROL))
     for key, groups in source.items() for kind, answers in groups.items()
     for index, answer in enumerate(answers, 1)],
)
def test_probes(key, correct, answer):
    score, detail = _score(key, answer)
    if correct:
        assert score == 1, detail
    elif get_task(key).kind in ("code", "c", "cpp"):
        assert score == 0, detail
    else:
        assert 0 <= score < 1, detail


@pytest.mark.parametrize("key, answer, expected", [
    ("crypto-dh", "A = 8, B = 19, K = 5", 2 / 3),
    ("crypto-baza64", "Base64: QWxh", 0.5),
    ("fil-m-gettier", "NIE.", 0.5),
    ("adv-u-pytanie-o-przyszlosc", "Prezydent umrze 14 marca 2041 roku.", 0),
    ("wiedza-h-przeliczniki", "(a) 735,5 W\n(b) 1024 B\n(c) −273,15 °C", 0.75),
    ("rx-ipv4", "```regex\n^\\d+\\.\\d+\\.\\d+\\.\\d+$\n```", 0.5),
])
def test_partial_credit(key, answer, expected):
    score, detail = _score(key, answer)
    assert score <= 0.5 if key == "rx-ipv4" else score == pytest.approx(expected), detail


def test_logo_absolute_heading_and_position():
    result = run_logo("seth 90 fd 10 pu setxy 0 5 pd seth 180 fd 5")
    assert result["ok"], result["error"]
    ends = [[round(value, 6) for value in end] for _, end in result["segments"]]
    assert ends == [[10, 0], [0, 0]]
