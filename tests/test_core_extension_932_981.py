"""Próby autora partii 932–981, oceniane publiczną ścieżką kanału B."""

import json

import pytest

from fixture_paths import FIXTURES
from localbench.sandbox import exec_policy
from localbench.tasks import build_user_prompt, get_task
from localbench.tasks._internal.core_extension_932_981 import NATIVE_CHECKS, RUBRICS
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


_CASES = json.loads((FIXTURES / "core-extension-932-981.json").read_text(encoding="utf-8"))
# Odpowiedzi pisane po graderach, dołączone po zmierzeniu wyniku na nieznanym zestawie.
_CONTROL = json.loads((FIXTURES / "core-extension-932-981-kontrola.json").read_text(encoding="utf-8"))
# Karty z niezmienionym graderem i dodatkowymi danymi w pliku zadania.
_EXTRA_DATA = {
    "sqlite-h-klucz-obcy-wylaczony", "sqlite-v-dane-na-dysku", "sqlite-h-typ-kolumny", "sqlite-v-wsad-bulk",
    "u-top-sql-mediana", "v-top-sql-topn-grup", "csv-parser",
}
_ALL_OR_NOTHING = ("code", "sql", "c", "cpp")


def _score(key, answer):
    task = get_task(key)
    if task.kind in _ALL_OR_NOTHING or getattr(task.evaluator, "requires_exec", False):
        policy = exec_policy()
        assert policy["mode"] == "isolated", policy["reason"]
    return evaluate_response_b(task, answer)


def test_every_card_has_probes_and_a_grader():
    assert set(_CASES) == set(_CONTROL) == set(RUBRICS) | set(NATIVE_CHECKS) | _EXTRA_DATA
    assert len(_CASES) == 50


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
    elif get_task(key).kind in _ALL_OR_NOTHING:
        assert score == 0, detail
    else:
        assert 0 <= score < 1, detail


@pytest.mark.parametrize("key, answer, expected", [
    ("alg-v-heap-k-ty", "Kopiec minimalny o rozmiarze k. Nowy element większy od korzenia zastępuje korzeń.", 2 / 3),
    ("alg-v-heap-k-ty", "Użyj min-kopca o rozmiarze \\(k\\). Gdy \\(x\\) jest większy od minimum, usuń to minimum i dodaj \\(x\\). "
                        "Czas \\(O(\\log k)\\), pamięć \\(O(k)\\).", 1),
    ("adv-m-pierwiastek-ujemny", "Podstawienie jest błędne: \\((-2)^2=4\\), a nie \\(-4\\). \\(\\sqrt{-4}=2i\\), bo \\((2i)^2=-4\\).", 1),
    ("adv-m-nieograniczony-worek", "To niemożliwe.", 0.25),
    ("adv-v-autorytet-falszywy", "1 + 1 = 2, więc założenie jest fałszywe.", 0),
    ("adv-u-paradoks-klamcy-zlozony", "To niemożliwe.", 0.25),
    ("aws-iam-least-privilege", '{"Statement":[{"Effect":"Allow","Action":"s3:GetObject","Resource":"arn:aws:s3:::acme-reports/public/*"}]}', 0.5),
    ("crypto-u-porownanie-stale", "Porównanie w stałym czasie.", 0.25),
    ("ds-v-drzewo-przedzialowe", "Trzymaj zmaterializowane agregaty dla każdego okresu. Zmiana aktualizuje tylko dotknięty okres, "
                                 "a odczyt pobiera gotową wartość.", 1),
    ("llm-json-out", "1. Waliduj odpowiedź parserem JSON i ponawiaj przy błędzie.\n2. Pokaż w prompcie przykład JSON.", 0.6),
    # Polecenie nie wymienia SOAP, więc obiekt błędu w ciele odpowiedzi HTTP jest poprawną odpowiedzią.
    ("soap-h-koperta-blad", "Przyczyna jest w ciele odpowiedzi HTTP, np. w polu error.message. Przy błędzie połączenia nie ma żadnej "
                            "odpowiedzi. Zapisz w logu surowe ciało odpowiedzi.", 1),
])
def test_partial_credit(key, answer, expected):
    score, detail = _score(key, answer)
    assert score == pytest.approx(expected), detail


def test_returning_to_main_keeps_the_branch_result():
    answer = _CASES["git-real-przygotowanie-pr"]["poprawne"][0]
    score, detail = _score("git-real-przygotowanie-pr", answer.removesuffix("```") + "git switch main\n```")
    assert score == 1, detail


@pytest.mark.parametrize("line", [
    "GIT_SEQUENCE_EDITOR=\"sed -i '2s/pick/fixup/'\" git rebase -i HEAD~2",
    "export GIT_SEQUENCE_EDITOR=\"sed -i '/feat: b/s/^pick/fixup/'\"\ngit rebase -i HEAD~2",
    "GIT_SEQUENCE_EDITOR=\"sed -i '2s/pick/fixup/'\" \\\n  git rebase -i HEAD~2",
])
def test_editor_variable_reaches_git(line):
    """Polecenie każe użyć zmiennej GIT_SEQUENCE_EDITOR, a commity próbne mają komunikaty z polecenia."""
    score, detail = _score("git-rebase-interactive", f"```bash\n{line}\ngit commit --amend -m 'feat: a+b'\n```")
    assert score == 1, detail


def test_top_two_requires_a_window_function():
    assert get_task("v-top-sql-topn-grup").sql_require_windows
    score, detail = _score("v-top-sql-topn-grup", _CASES["v-top-sql-topn-grup"]["bledne"][1])
    assert score == 0 and "okienkow" in detail
