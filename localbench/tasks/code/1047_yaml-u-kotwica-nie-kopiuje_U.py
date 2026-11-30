# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-u-kotwica-nie-kopiuje
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""yaml-u-kotwica-nie-kopiuje — YAML: alias to referencja, nie kopia (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
import copy

_T: list[Task] = [
    Task(key="yaml-u-kotwica-nie-kopiuje", domain="yaml", level=6, tags=["statyczna"],
             title="YAML: alias to referencja, nie kopia (ultra hard)",
             prompt=(
                 "Wczytujesz YAML:\n"
                 "`a: &x {lista: [1, 2]}`\n"
                 "`b: *x`\n"
                 "Potem w Pythonie robisz `data['b']['lista'].append(3)`.\n"
                 "a) Co pokaże `data['a']['lista']`? Wyjaśnij mechanizm.\n"
                 "b) Dlaczego YAML nazywa to „aliasem”, a nie „kopią”?\n"
                 "c) Jak uzyskać niezależną kopię?\n"
                 "d) Jaki to problem przy serializacji z powrotem do YAML i jak go wykryć?"
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["ta sam", "ten sam obiekt", "współdzielon", "wspoldzielon", "referencj"],
                 ["[1, 2, 3]", "1, 2, 3", "trójk", "trojka", "zmutowan", "się zmieni", "sie zmieni"],
                 ["alias", "odwołani", "odwolani", "referencj", "wskazuj"],
                 ["deepcopy", "deep copy", "głębok", "glebok", "kopiuj"],
                 ["anchor", "kotwic", "&id", "ponownie użyje", "ponownie uzyje"],
                 ["id(", "sprawdź tożsamość", "sprawdz tozsamosc", "ten sam id", "ten sam obiekt",
                 "ta sama referencja", "operator is", "funkcja id"],
             ]),
             solution=(
                 'a) `data["a"]["lista"]` pokaże `[1, 2, 3]` — alias `*x` NIE kopiuje '
                 'obiektu, tylko wstawia referencję do tego samego obiektu w pamięci, '
                 'więc mutacja przez `b` jest widoczna przez `a`.\n'
                 'b) Bo `*x` to odwołanie do węzła zdefiniowanego przez kotwicę — model '
                 'grafu, nie kopiowanie tekstu (wyjątek: parsery z opcją „merge” kopiują).\n'
                 'c) `copy.deepcopy(data["b"])` albo wczytać z `yaml.load(..., )` z '
                 'parametrem wyłączającym aliasy — najprościej deepcopy.\n'
                 'd) Serializacja z powrotem użyje tej samej kotwicy (`&id001`) dla obu '
                 'wystąpień — wynikowy plik będzie miał alias tam, gdzie myślałeś, że są '
                 'dwie niezależne mapy. Wykryć: porównać `id(a["lista"]) == id(b["lista"])` '
                 'albo sprawdzić, czy w wyniku jest `*id`.'
             ),
             expect="""Alias = referencja (mutacja widoczna w obu); deepcopy; serializacja doda kotwicę.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: [1, 2, 3], 1, 2, 3, trójk, trojka, zmutowan, się zmieni, sie zmieni, id(, sprawdź tożsamość, sprawdz tozsamosc, ten sam id, ten sam obiekt, ta sama referencja, operator is, funkcja id.""")
]


def fill() -> None:
    register(_T)
