"""Próby autora partii 910–931, oceniane publiczną ścieżką kanału B."""

import json

import pytest

from fixture_paths import FIXTURES
from localbench.sandbox import exec_policy
from localbench.tasks import build_user_prompt, get_task
from localbench.tasks._internal.core_extension_910_931 import RUBRICS
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


_CASES = json.loads((FIXTURES / "core-extension-910-931.json").read_text(encoding="utf-8"))
# Odpowiedzi pisane po graderach, dołączone po zmierzeniu wyniku na nieznanym zestawie.
_CONTROL = json.loads((FIXTURES / "core-extension-910-931-kontrola.json").read_text(encoding="utf-8"))
# Karty z niezmienionym graderem albo ze zmienionymi próbami wykonawczymi.
_OTHER = {"fil-v-kwant-istnienie", "crypto-vigenere-kod", "log-kod-tabela-prawdy", "clean-bledy"}


def _score(key, answer):
    task = get_task(key)
    if task.kind == "code":
        policy = exec_policy()
        assert policy["mode"] == "isolated", policy["reason"]
    return evaluate_response_b(task, answer)


def test_every_card_has_probes_and_a_grader():
    assert set(_CASES) == set(_CONTROL) == set(RUBRICS) | _OTHER
    assert len(_CASES) == 22


@pytest.mark.parametrize("key", _CASES)
def test_reference_and_prompt(key):
    task = get_task(key)
    score, detail = _score(key, reference_solution(task))
    assert score == 1, detail
    score, detail = _score(key, build_user_prompt(task))
    assert score == 0, detail


@pytest.mark.parametrize(
    "key, correct, answer",
    [pytest.param(key, kind == "poprawne", answer, id=f"{name}-{key}-{kind}-{index}")
     for name, source in (("autor", _CASES), ("kontrola", _CONTROL))
     for key, groups in source.items() for kind, answers in groups.items()
     for index, answer in enumerate(answers, 1)],
)
def test_probes(key, correct, answer):
    score, detail = _score(key, answer)
    if correct:
        assert score == 1, detail
    elif get_task(key).kind == "code":
        assert score == 0, detail
    else:
        assert 0 <= score < 1, detail


@pytest.mark.parametrize("key, answer, expected", [
    ("llm-top-k-nucleus", "Zbiór: A, B, C", 0.5),
    ("llm-top-k-nucleus", "Zbiór: A, B\nSuma wynosi 0,8.", 0),
    ("adv-v-trzech-rodzicow", "To niemożliwe.", 0.25),
    ("crypto-v-wymiana-klucza", "Pośrednik może podmienić wartości i ustalić dwa klucze.", 0.5),
    ("anomalie-skok-poziomu", "Od dnia 9 mamy zmianę poziomu (level shift).", 1 / 3),
    ("anomalie-skok-poziomu", "Od dnia 10 mamy zmianę poziomu, która się utrzymuje.", 0),
    # Polecenie nie wymienia SOAP, więc ogólny kontrakt komunikatu jest poprawną odpowiedzią.
    ("soap-v-styl-kodowania", "O interpretacji decyduje kontrakt i format serializacji. Obie strony powinny używać "
                              "wspólnego schematu i testów kontraktowych.", 1),
])
def test_partial_credit(key, answer, expected):
    score, detail = _score(key, answer)
    assert score == pytest.approx(expected), detail


def test_truth_table_accepts_list_or_text():
    """Polecenie nie ustala, czy ONP jest listą tokenów, czy napisem ze spacjami."""
    solution = reference_solution(get_task("log-kod-tabela-prawdy"))
    for tokens in ("expr", "expr.split()"):
        score, detail = _score("log-kod-tabela-prawdy", solution.replace("for tok in expr:", f"for tok in {tokens}:"))
        assert score == 1, detail
