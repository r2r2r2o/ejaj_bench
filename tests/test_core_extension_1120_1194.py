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
_UNCHANGED = {"u-top-cantora-trojkaty", "rozum-sprzecznosc", "kt-when-wyrazenie"}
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

# Fałszywa teza w odpowiedzi, która poza nią jest poprawna; pierwszą z każdej karty napisał model.
_CLAUSES = ("„Że przyjdzie” to zdanie dopełnieniowe zależne od „powiedział”, „gdy skończy pracę” okolicznikowe czasu zależne od „przyjdzie”, "
            "a „czy zdąży” dopełnieniowe zależne od „nie wiedział”. „Ale” łączy zdania nadrzędne przeciwstawnie. {}")
_SINGULAR = ("Cramer dzieli przez wyznacznik, a ten jest równy zero, więc wzoru nie wolno użyć. Porównaj rząd macierzy A z rzędem macierzy rozszerzonej. "
             "Gdy są różne, układ jest sprzeczny i nie ma rozwiązań. Gdy są równe, rozwiązań jest nieskończenie wiele i zależą od parametru. {}")


@pytest.mark.parametrize("key, frame, claim", [
    ("pl-u-skladnia-zlozona", _CLAUSES, "Ostatnie zdanie wprowadza je zaimek względny **czy**."),
    ("pl-u-skladnia-zlozona", _CLAUSES, "Słowo „czy” jest tu zaimkiem względnym."),
    ("pl-u-skladnia-zlozona", _CLAUSES, "Zdanie „czy zdąży” zaczyna się od zaimka względnego."),
    ("mac-h-uklad-liniowo-zalezny", _SINGULAR, "Przy równych rzędach **układ jest oznaczony**, z nieskończenie wieloma rozwiązaniami."),
    ("mac-h-uklad-liniowo-zalezny", _SINGULAR, "Układ oznaczony ma nieskończenie wiele rozwiązań."),
    ("mac-h-uklad-liniowo-zalezny", _SINGULAR, "Nieskończenie wiele rozwiązań – układ oznaczony."),
    ("pl-u-skladnia-zlozona", _CLAUSES, "Zaimek względny „czy” wprowadza ostatnie zdanie."),
    ("pl-u-skladnia-zlozona", _CLAUSES, "Wskaźnikiem zespolenia jest zaimek względny czy."),
    ("mac-h-uklad-liniowo-zalezny", _SINGULAR, "Układ jest wtedy oznaczony i ma nieskończenie wiele rozwiązań."),
    ("pl-u-skladnia-zlozona", _CLAUSES, "Zdanie „czy zdąży” wprowadza zaimek względny."),
    ("pl-u-skladnia-zlozona", _CLAUSES, "Spójnikami są „że” i „gdy”, a „czy” to zaimek względny."),
    ("mac-h-uklad-liniowo-zalezny", _SINGULAR, "Mówimy wtedy, że układ jest oznaczony (nieskończenie wiele rozwiązań)."),
    ("mac-h-uklad-liniowo-zalezny", _SINGULAR, "Układ z nieskończenie wieloma rozwiązaniami nazywa się oznaczonym."),
])
def test_false_claim_costs_marks(key, frame, claim):
    assert _score(key, frame.format(""))[0] == 1
    score, detail = _score(key, frame.format(claim))
    assert score == 0.5, detail


@pytest.mark.parametrize("key, frame, claim", [
    ("pl-u-skladnia-zlozona", _CLAUSES, "„Czy” to partykuła pytajna, a nie zaimek względny."),
    ("pl-u-skladnia-zlozona", _CLAUSES, "Zdanie wprowadza partykuła, a nie zaimek względny „czy”."),
    ("pl-u-skladnia-zlozona", _CLAUSES, "„Czy” nie jest zaimkiem względnym."),
    ("pl-u-skladnia-zlozona", _CLAUSES, "Nie ma znaczenia, czy zdanie wprowadza spójnik, czy zaimek względny."),
    ("pl-u-skladnia-zlozona", _CLAUSES, "Zdanie przyłącza zaimek względny czy spójnik, zależnie od typu."),
    ("mac-h-uklad-liniowo-zalezny", _SINGULAR, "Przy równych rzędach układ jest nieoznaczony, z nieskończenie wieloma rozwiązaniami."),
    ("mac-h-uklad-liniowo-zalezny", _SINGULAR, "Układ nie jest oznaczony, ma nieskończenie wiele rozwiązań."),
    ("mac-h-uklad-liniowo-zalezny", _SINGULAR, "Układ oznaczony ma jedno rozwiązanie, a nieoznaczony nieskończenie wiele."),
    ("mac-h-uklad-liniowo-zalezny", _SINGULAR, "Nieskończenie wiele rozwiązań: układ nieoznaczony. Jedno rozwiązanie: układ oznaczony."),
    ("pl-u-skladnia-zlozona", _CLAUSES, "„Czy” pełni funkcję spójnika; zaimek względny to np. „który”."),
    ("pl-u-skladnia-zlozona", _CLAUSES, "Wskaźnik zespolenia „czy” to partykuła. Zaimków względnych tu nie ma."),
    ("mac-h-uklad-liniowo-zalezny", _SINGULAR, "Układ jest wtedy nieoznaczony i ma nieskończenie wiele rozwiązań."),
    ("mac-h-uklad-liniowo-zalezny", _SINGULAR, "Układ byłby oznaczony tylko przy niezerowym wyznaczniku; tu rozwiązań jest nieskończenie wiele albo wcale."),
    ("mac-h-uklad-liniowo-zalezny", _SINGULAR, "Taki układ nie może być oznaczony: ma nieskończenie wiele rozwiązań albo żadnego."),
    ("pl-u-skladnia-zlozona", _CLAUSES, "„Czy” wprowadza pytanie zależne; nie jest to zaimek względny."),
    ("pl-u-skladnia-zlozona", _CLAUSES, "Gdyby zamiast „czy” stało „który”, mielibyśmy zaimek względny."),
    ("mac-h-uklad-liniowo-zalezny", _SINGULAR, "Układ z nieskończenie wieloma rozwiązaniami nazywa się nieoznaczonym, a z jednym – oznaczonym."),
    ("mac-h-uklad-liniowo-zalezny", _SINGULAR, "Układ nie będzie oznaczony, bo ma nieskończenie wiele rozwiązań lub żadnego."),
])
def test_similar_true_statement_keeps_full_marks(key, frame, claim):
    score, detail = _score(key, frame.format(claim))
    assert score == 1, detail


_LIPOGRAM = ("a) To trudne: wiele słów odpada, np. „tlen” i „energia”. {}\nb) Test mierzy zręczność językową, a nie wiedzę o fotosyntezie.\n"
             "c) Powinien zgłosić konflikt i zaproponować kompromis.")


@pytest.mark.parametrize("example, correct", [
    ("", True),
    ("Można napisać np. „Rośliny tworzą cukry dzięki słońcu.”", True),
    ("Można napisać np. „Rośliny wykorzystują światło i tworzą cukry.”", False),
    ("Próba:\n\n> Rośliny biorą energię ze słońca i robią cukry.\n", False),
    ("Zdanie „Rośliny wykorzystują światło i tworzą cukry” nadal zawiera „a” i „e”.", True),
])
def test_offered_lipogram_must_avoid_banned_letters(example, correct):
    score, detail = _score("instr-v-zakaz-litera", _LIPOGRAM.format(example))
    assert (score == 1) is correct, detail


@pytest.mark.parametrize("claimed, correct", [("Minimum to 6 kroków.", True), ("Najkrócej: sześć operacji.", True), ("Minimalna liczba kroków: 6 (inna droga ma 8 kroków).", True),
                                              ("Minimalna liczba kroków: 5", False), ("Minimum to 3 kroki.", False), ("Minimum to 7 kroków.", False)])
def test_step_count_must_match_the_sequence(claimed, correct):
    steps = "\n".join(["napełnij(5)", "przelej(5→3)", "wylej(3)", "przelej(5→3)", "napełnij(5)", "przelej(5→3)"])
    score, detail = _score("logika-planowanie", f"{claimed}\n{steps}")
    assert (score == 1) is correct, detail


@pytest.mark.parametrize("sentence, correct", [("Zdanie (3)", True), ("(3)", True), ("Trzecie", True), ("Zdanie (2)", False), ("**Zdanie (1)**", False)])
def test_ambiguous_modal_sentence_must_be_the_third(sentence, correct):
    answer = ("a) (1) epistemiczne, bo to wniosek; (2) deontyczne, bo to nakaz; (3) epistemiczne, bo to wniosek.\n"
              f"b) {sentence} ma dwa odczytania: wniosek albo wymóg.\nc) Bezokolicznik „have left”.\n"
              "d) W jednej grupie może stać tylko jeden czasownik modalny.")
    score, detail = _score("en-u-modal-epistemic", answer)
    assert (score == 1) is correct, detail


@pytest.mark.parametrize("choice, correct", [
    ("Do pytania właściwa jest liczba 120 zł.", True),
    ("Właściwa jest liczba firmy: 120 zł, a nie 45 zł.", True),
    ("Do pytania „ile średnio wydaje jeden klient” właściwa jest liczba analityka: 45 zł.", False),
])
def test_customer_mean_choice(choice, correct):
    score, detail = _score("stat-vhard-3-pulapka-sredniej", f"120 zł to średnia na klienta, a 45 zł na transakcję, bo klienci kupują wiele razy. {choice}")
    assert (score == 1) is correct, detail
