# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=xml-v-xpath-atrybut-tekst
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""xml-v-xpath-atrybut-tekst — XML: //a/@b vs //a/text() (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="xml-v-xpath-atrybut-tekst", domain="xml", level=5, tags=["statyczna"],
             title="XML: //a/@b vs //a/text() (very hard)",
             prompt=(
                 "Czym różni się `//ksiazka/@id` od `//ksiazka/text()`? Podaj, co dokładnie zwraca "
                 "każde z nich i kiedy wyniki będą puste."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['węzły atrybutów', 'wezly atrybutow', 'węzeł atrybutu', 'node-set atrybutów'],
                 ['bezpośredni', 'bezposredni', 'dzieci', 'child'],
                 ['tekst z pod-elementów', 'tekst z pod-elementow', 'nie zagnieżdżon', 'nie zagniezdzon'],
                 ['pusty', 'puste', 'nic nie zwr', 'brak dopasowan'],
                 ['text()', 'węzły tekstowe', 'wezly tekstowe'],
             ]),
             solution=(
                 "`//ksiazka/@id` zwraca WĘZŁY ATRYBUTÓW `id` każdej książki. `//ksiazka/text()` "
                 "zwraca węzły TEKSTU będące BEZPOŚREDNIMI dziećmi książki — czyli sam tekst "
                 "między tagami, a nie tekst z pod-elementów. Wynik bywa pusty, gdy: "
                 "atrybut nie istnieje (dla @id), albo gdy tekst siedzi w pod-elementach "
                 "(`<ksiazka><tytul>X</tytul></ksiazka>` — `text()` książki jest puste), a także "
                 "gdy w XML są tylko białe znaki/formatowanie."
             ),
             expect="@id = węzły atrybutów; text() = tylko bezpośredni tekst (nie z dzieci).")
]


def fill() -> None:
    register(_T)
