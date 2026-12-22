"""Próby autora partii 832–859, oceniane publiczną ścieżką kanału B."""

import json

import pytest

from fixture_paths import FIXTURES
from localbench.sandbox import exec_policy
from localbench.tasks import build_user_prompt, get_task
from localbench.tasks._internal.core_extension_832_859 import NATIVE_CHECKS, RUBRICS
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


_CASES = json.loads((FIXTURES / "core-extension-832-859.json").read_text(encoding="utf-8"))
# Odpowiedzi pisane po graderach, dołączone po zmierzeniu wyniku na nieznanym zestawie.
_CONTROL = json.loads((FIXTURES / "core-extension-832-859-kontrola.json").read_text(encoding="utf-8"))


def _marks(key):
    """C i C++ wymagają kompilatora, więc idą w przebiegu `toolchain`."""
    return [pytest.mark.toolchain] if key in NATIVE_CHECKS else []


def _score(key, answer):
    task = get_task(key)
    if key in NATIVE_CHECKS:
        policy = exec_policy()
        assert policy["mode"] == "isolated", policy["reason"]
    return evaluate_response_b(task, answer)


def test_every_card_has_probes_and_a_grader():
    assert set(_CASES) == set(_CONTROL) == set(NATIVE_CHECKS) | set(RUBRICS)
    assert len(_CASES) == 28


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
    elif key in NATIVE_CHECKS:
        assert score == 0, detail
    else:
        assert 0 <= score < 1, detail


@pytest.mark.parametrize("key, answer, expected", [
    ("asp-middleware", "```csharp\nbuilder.Services.AddScoped<IMyService, MyService>();\n```", 0.25),
    ("cs-thread-safe", "```csharp\nclass Counter { int _v; public void Increment() => Interlocked.Increment(ref _v);"
                       " public int Value => _v; }\n```", 0.5),
    ("ts-utility-types", "```ts\ntype UserPatch = Partial<User>;\n```", 0.5),
    ("ts-strict-null", "```ts\nfunction greet(name?: string) { return 'Hej ' + name!; }\n```", 0),
    ("aws-s3-policy-public", "Nie da się tego zrobić.", 0),
])
def test_partial_credit(key, answer, expected):
    score, detail = _score(key, answer)
    assert score == pytest.approx(expected), detail
