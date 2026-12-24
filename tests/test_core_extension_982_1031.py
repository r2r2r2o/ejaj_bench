"""Próby autora partii 982–1031, oceniane publiczną ścieżką kanału B."""

import json

import pytest

from fixture_paths import FIXTURES
from localbench.sandbox import exec_policy
from localbench.tasks import build_user_prompt, get_task
from localbench.tasks._internal.core_extension_982_1031 import NATIVE_CHECKS, RUBRICS
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


_CASES = json.loads((FIXTURES / "core-extension-982-1031.json").read_text(encoding="utf-8"))
# Odpowiedzi pisane po graderach, dołączone po zmierzeniu wyniku na nieznanym zestawie.
_CONTROL = json.loads((FIXTURES / "core-extension-982-1031-kontrola.json").read_text(encoding="utf-8"))
# Karty, których dotychczasowy grader przeszedł wszystkie próby bez zmian.
_UNCHANGED = {"gh-pr-analiza"}
_ALL_OR_NOTHING = ("code", "sql", "c", "cpp")


def _score(key, answer):
    task = get_task(key)
    if task.kind in _ALL_OR_NOTHING or getattr(task.evaluator, "requires_exec", False):
        policy = exec_policy()
        assert policy["mode"] == "isolated", policy["reason"]
    return evaluate_response_b(task, answer)


def test_every_card_has_probes_and_a_grader():
    assert set(_CASES) == set(_CONTROL) == set(RUBRICS) | set(NATIVE_CHECKS) | _UNCHANGED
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


@pytest.mark.parametrize("command, accepted", [
    ("find /var/log -type f -name '*.log' -mtime +7 -delete", True),
    ("find /var/log -type f -iname '*.log' -mtime +6 -delete", True),
    (r"find /var/log -type f -name \*.log -mtime +7 -exec rm {} \;", True),
    ("find /var/log -type f -name '*.log' -mtime +7 -print0 | xargs -0 rm -f", True),
    # `-delete` przed testami usuwa cały katalog, a niecytowany wzorzec rozwija powłoka.
    ("find /var/log -type f -delete -name '*.log' -mtime +7", False),
    ("find /var/log -type f -name *.log -mtime +7 -delete", False),
    ("find /var/log -type f -name '*.log' -o -mtime +7 -delete", False),
    ("find /var/log -type f -name '*.log' -mtime +7 -print0 | xargs -0 rm", False),
    ("find /var -type f -name '*.log' -mtime +7 -delete", False),
])
def test_find_arguments_and_order(command, accepted):
    score, detail = _score("linux-find", f"```bash\n{command}\n```")
    assert (score == 1) is accepted, detail


@pytest.mark.parametrize("predicate, expected", [
    ("wlasciciel = session_user", 1),
    ("wlasciciel = current_user::text", 1),
    ("(select current_user) = wlasciciel", 1),
    ("wlasciciel = current_user OR true", 0),
    ("wlasciciel <> current_user", 0),
])
def test_equivalent_row_policies(predicate, expected):
    answer = ("ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\n"
              f"CREATE POLICY p ON dokumenty USING ({predicate});\nBez polityki nikt nie widzi wierszy.")
    score, detail = _score("pg-rls-statycznie", answer)
    assert score == expected, detail


def test_check_clause_must_match_the_policy():
    answer = ("ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\n"
              "CREATE POLICY p ON dokumenty USING (wlasciciel = current_user) WITH CHECK ({});\nBez polityki nikt nie widzi wierszy.")
    assert _score("pg-rls-statycznie", answer.format("wlasciciel = current_user"))[0] == 1
    assert _score("pg-rls-statycznie", answer.format("true"))[0] == 0


def test_shebang_does_not_reject_a_correct_script():
    """Piaskownica odrzuca ścieżki absolutne, więc `#!/bin/bash` zerował poprawny skrypt."""
    script = reference_solution(get_task("linux-bash-real-sum")).replace("```bash\n", "```bash\n#!/bin/bash\n")
    assert "#!/bin/bash" in script
    score, detail = _score("linux-bash-real-sum", script)
    assert score == 1, detail


def test_last_labelled_count_wins():
    assert _score("alg-binary-search-porownania", "Porównania: 9? Nie, 2^9 = 512 to za mało.\nPorównania: 10")[0] == 1
    assert _score("alg-binary-search-porownania", "Porównania: 10\nPoprawka: Porównania: 11")[0] == 0


def test_numbered_commands_may_use_separate_blocks():
    first, second = _CASES["gh-znajdz-konfiguracje"]["poprawne"][0].split("```bash\n")[1].split("```")[0].strip().splitlines()
    numbered = "1. Zawartość pliku:\n```bash\n{}\n```\n\n2. Samo wymaganie:\n```bash\n{}\n```\n3. Inny branch: `?ref=BRANCH`."
    score, detail = _score("gh-znajdz-konfiguracje", numbered.format(first, second))
    assert score == 1, detail
    # Bez numeracji z polecenia nadal działa tylko pierwszy blok.
    assert _score("gh-znajdz-konfiguracje", numbered.format(first, second).replace("2. Samo", "Samo"))[0] < 1


@pytest.mark.parametrize("key, answer", [
    ("git-v-trzy-drzewa", "Katalog roboczy, indeks i commit (HEAD). `--soft` zostawia zmiany w indeksie, `--mixed` przenosi je do katalogu "
                          "roboczego, a `--hard` usuwa je z obu miejsc."),
    ("gcp-u-sa-impersonacja", "Wywołujący dostaje `roles/iam.serviceAccountTokenCreator` na koncie docelowym i używa `--impersonate-service-account`. "
                              "Docelowe konto usługi musi mieć role do bucketu."),
])
def test_wordings_first_missed_in_model_answers(key, answer):
    score, detail = _score(key, answer)
    assert score == 1, detail


@pytest.mark.parametrize("key, claim", [
    ("pbi-v-relacja-wiele-do-wielu", "Wynika to z mnożenia wierszy przy JOIN."),
    ("pbi-v-relacja-wiele-do-wielu", "Fizyczne wiersze się mnożą."),
    ("pbi-v-kontekst-filtru", "Filtr w CALCULATE nigdy nie nadpisuje filtra zewnętrznego."),
    ("pbi-v-bezpieczenstwo-wierszy", "Każda tabela musi mieć regułę."),
    ("pbi-h-tabela-kalendarza", "Tabelę zawsze trzeba oznaczyć."),
    ("prog-h-lock-po-await", "Await automatycznie zwalnia blokadę."),
])
def test_established_false_claims_still_cap_the_score(key, claim):
    score, detail = _score(key, reference_solution(get_task(key)) + "\n" + claim)
    assert score <= 0.5, detail
