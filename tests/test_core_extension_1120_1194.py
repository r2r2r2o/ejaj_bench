"""Próby partii 1120–1194, oceniane publiczną ścieżką kanału B.

Java, Kotlin i PostgreSQL wymagają `tools/jdk`, `tools/kotlinc` i `tools/pg/node_modules`,
więc ich próby mają znacznik `toolchain`, a bez narzędzi są pomijane.
"""

import json

import pytest

from fixture_paths import FIXTURES
from localbench import native, native_ext
from localbench.sandbox import exec_policy
from localbench.tasks import build_user_prompt, get_task
from localbench.tasks._internal.core_extension_1120_1194 import FALSE_CLAIMS, NATIVE_CHECKS, RUBRICS
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


def _cases(suffix=""):
    return json.loads((FIXTURES / f"core-extension-1120-1194{suffix}.json").read_text(encoding="utf-8"))


_CASES = _cases()
# Zestawy kontrolne pisali osobni agenci z samych poleceń i wzorców, bez wglądu w gradery.
# Dołączono je po zmierzeniu wyniku na nieznanym zestawie i poprawkach.
_CONTROL, _CONTROL_2 = _cases("-kontrola"), _cases("-kontrola2")
# Karty, których dotychczasowe gradery przeszły wszystkie próby bez zmian.
_UNCHANGED = {"logika-planowanie", "u-top-cantora-trojkaty", "rozum-sprzecznosc", "kt-when-wyrazenie"}
_TOOLCHAINS = ("java", "kotlin", "postgres")


def _marks(key):
    return [pytest.mark.toolchain] if get_task(key).kind in _TOOLCHAINS else []


def _score(key, answer):
    task = get_task(key)
    if task.kind in _TOOLCHAINS:
        status = native.toolchain_status() | native_ext.toolchain_status()
        if not status[task.kind]["ok"]:
            pytest.skip(f"brak narzędzi: {task.kind}")
        policy = exec_policy()
        assert policy["mode"] == "isolated", policy["reason"]
    return evaluate_response_b(task, answer)


def test_every_card_has_probes_and_a_grader():
    assert set(_CASES) == set(_CONTROL) == set(RUBRICS) | set(NATIVE_CHECKS) | _UNCHANGED
    assert set(_CONTROL_2) == {key for key in _CASES if get_task(key).kind not in _TOOLCHAINS}
    assert set(FALSE_CLAIMS) <= set(RUBRICS)
    assert len(_CASES) == 75


@pytest.mark.parametrize("key", [pytest.param(key, marks=_marks(key)) for key in _CASES])
def test_reference_and_prompt(key):
    task = get_task(key)
    score, detail = _score(key, reference_solution(task))
    assert score == 1, detail
    score, detail = _score(key, build_user_prompt(task))
    assert score == 0, detail


@pytest.mark.parametrize(
    "key, correct, answer",
    [
        pytest.param(key, group == "poprawne", answer, marks=_marks(key), id=f"{name}-{key}-{group}-{index}")
        for name, cases in (("autor", _CASES), ("kontrola", _CONTROL), ("kontrola2", _CONTROL_2))
        for key, groups in cases.items()
        for group, answers in groups.items()
        for index, answer in enumerate(answers, 1)
    ],
)
def test_probes(key, correct, answer):
    score, detail = _score(key, answer)
    if correct:
        assert score == 1, detail
    elif get_task(key).kind in _TOOLCHAINS:
        assert score == 0, detail
    else:
        assert score < 1, detail


@pytest.mark.parametrize("key, answer", [
    ("basic-prawd-kostka", "P = 1/6 = 16,(6)%"),
    ("instr-h-sprzecznosc", "a) Tak. Przykład: „Czerwony, zielony, niebieski — trzy barwy.”\nb) Żaden warunek.\nc) Podać to zdanie."),
    ("xml-v-xinclude", "Domyślny parser nie wczytuje zasobu z `href`; potrzebny jest procesor obsługujący XInclude. "
                       "Walidacja przechodzi, bo schemat dopuszcza ten element przez `xs:any`."),
])
def test_wordings_first_missed_in_model_answers(key, answer):
    score, detail = _score(key, answer)
    assert score == 1, detail


def test_tree_may_be_drawn_with_box_characters():
    tree = "```text\n/\n└── a\n    ├── b\n    │   ├── c\n    │   └── d\n    └── e\n        └── f\n```\n"
    rest = "Segmenty każdej ścieżki wstawiam do trie. Lista nie odtwarza jednoznacznie oryginału: nie zna kolejności ani powtórzeń."
    assert _score("xml-u-rekonstrukcja-dokumentu", tree + rest)[0] == 1
    assert _score("xml-u-rekonstrukcja-dokumentu", tree.replace("    │   └── d", "    ├── d") + rest)[0] < 1


def test_claimed_word_count_must_match_the_example():
    answer = "Liczymy słowa oddzielone spacjami. Interpunkcja przy słowie nie tworzy nowego słowa; np. „Tak, odpowiedź!” to {} słowa."
    assert _score("instr-h-liczba-a-slowo", answer.format("dwa"))[0] == 1
    assert _score("instr-h-liczba-a-slowo", answer.format("trzy"))[0] < 1
