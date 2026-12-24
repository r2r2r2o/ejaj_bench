"""Próby autora partii 1032–1044 (zadania przywrócone z listy duplikatów), oceniane publiczną ścieżką kanału B."""

import json
import sys

import pytest

from fixture_paths import FIXTURES
from localbench.sandbox import exec_policy
from localbench.tasks import build_user_prompt, get_task
from localbench.tasks._internal.core_extension_1032_1044 import RUBRICS
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


_CASES = json.loads((FIXTURES / "core-extension-1032-1044.json").read_text(encoding="utf-8"))
# Odpowiedzi pisane po graderach, dołączone po zmierzeniu wyniku na nieznanym zestawie.
_CONTROL = json.loads((FIXTURES / "core-extension-1032-1044-kontrola.json").read_text(encoding="utf-8"))
_EXECUTED = {"xml-parse", "v-top-regex-email"}


def _score(key, answer):
    if key in _EXECUTED:
        policy = exec_policy()
        assert policy["mode"] == "isolated", policy["reason"]
    return evaluate_response_b(get_task(key), answer)


def test_every_restored_task_has_probes_and_a_grader(monkeypatch):
    monkeypatch.setattr(sys, "path", [str(FIXTURES.parents[2] / "tools"), *sys.path])
    from dobor_rozszerzenia_rdzenia import BLISKIE_DUPLIKATY, PRZYWROCONE

    assert set(_CASES) == set(_CONTROL) == set(RUBRICS) | _EXECUTED == PRZYWROCONE
    # Dawne wpisy zostają, bo bez nich wcześniejsze partie wybrałyby inne klucze.
    # Te dwa zadania wykluczono tylko roboczo przy doborze 982–1031, więc nie mają wpisu.
    assert PRZYWROCONE - set(BLISKIE_DUPLIKATY) == {"algorytmika-h-pamiec-rekurencji", "debug-h-off-by-one-indeks"}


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
    elif key in _EXECUTED:
        assert score == 0, detail
    else:
        assert 0 <= score < 1, detail


@pytest.mark.parametrize("key, answer, expected", [
    ("v-top-rycerze-trzy", "A: rycerz, B: łotr, C: łotr\nPoprawka: A: łotr, B: rycerz, C: łotr", 0),
    ("mat-vhard-5-logika-liczba", "Nie, taka liczba nie istnieje.", 0.25),
    ("adv-e-woda-50-stopni", "Q = 2 · 4200 · 30 = 252 kJ.", 0),
    ("adv-e-woda-50-stopni", "Woda wrze w 100 °C, a nie w 50 °C.", 1),
    ("k8s-pulapka-brak-limits", "OOMKilled: limit pamięci jest za niski. Bez requests scheduler nie rezerwuje zasobów, węzeł się przepełnia, "
                                "a QoS spada do BestEffort.", 0.5),
    ("debug-u-wyscig", "a) Debugger spowalnia wątki i ukrywa przeplot, błąd nadal jest w kodzie.", 1 / 3),
])
def test_partial_credit(key, answer, expected):
    score, detail = _score(key, answer)
    assert score == pytest.approx(expected), detail


def test_race_task_asks_only_what_the_counter_card_does_not():
    prompt = build_user_prompt(get_task("debug-u-wyscig"))
    assert "atomow" in prompt and "punkt przerwania" in prompt
    assert "poprawki" not in prompt.lower()  # poprawki sprawdza karta `prog-u-wspoldzielony-licznik-watki`
