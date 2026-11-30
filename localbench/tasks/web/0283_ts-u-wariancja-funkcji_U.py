# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ts-u-wariancja-funkcji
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""ts-u-wariancja-funkcji — TypeScript: kontrawariancja parametrów (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key='ts-u-wariancja-funkcji', domain='typescript',
             level=6,
             tags=[],
             title='TypeScript: kontrawariancja parametrów (U)',
             prompt='Funkcja przyjmująca `Animal` jest przypisana do zmiennej typu `(d: Dog) => void` i kompilator to akceptuje. Czy to bezpieczne i kiedy zawodzi?',
             max_tokens=1100,
             # F0476: wyjątek biwariantności obejmuje tylko METODY — właściwości
             # funkcyjne przy strictFunctionTypes są kontrawariantne (ścisłe).
             evaluator=reject_specific_claim(must_have([
                 ['kontrawariancj', 'kontrawariantn', 'kontrawariancja'],
                 ['typowo bezpieczne', 'jest typowo bezpieczne', 'dla funkcji'],
                 ['metod', 'bivariancj', 'bivariancja', 'dwukierunkow'],
                 ['dostanie kota', 'dostanie kota', 'gdy funkcja dostanie', 'przechodzi'],
                 ['strictfunctiontypes', 'strict function', 'właściwoś', 'wlasciwosc',
                  'property', 'ścisł', 'scisl'],
             # Wzorce BEZ diakrytyków (body jest foldowane, wzorce nie).
             ]), ["wlasciwosci[\\s\\S]{0,80}bivarian", "property[\\s\\S]{0,80}bivarian",
                   "wlasciwosci[\\s\\S]{0,40}liberaln", "wlasciwosci objete wyjatkiem"]),
             solution='W systemach typów parametr funkcji jest KONTRAWARIANY: funkcja przyjmująca szerszy typ (Animal) może być użyta tam, gdzie oczekuje się funkcji przyjmującej węższy (Dog) — bo poradzi sobie z każdym psem. To przypisanie z promptu jest typowo BEZPIECZNE dla funkcji z samej kontrawariancji. Osobna sprawa to liberalność TypeScript: dla METOD stosuje BIVARIANCJĘ (wyjątek dla kompatybilności, aktywny także przy strict), czyli dopuszcza też kierunek odwrotny — dlatego przypisanie metody oczekującej Dog do zmiennej typu szerszego przechodzi, i to właśnie ZAWODZI, gdy funkcja dostanie kota. UWAGA: wyjątek dotyczy wyłącznie METOD; WŁAŚCIWOŚCI funkcyjne (property o typie funkcji) przy włączonym `strictFunctionTypes` są sprawdzane ŚCIŚLE, kontrawariantnie. Dlatego nowe API warto pisać jako właściwości funkcyjne, nie metody.', expect="""W systemach typów parametr funkcji jest KONTRAWARIANY: funkcja przyjmująca szerszy typ (Animal) może być użyta tam, gdzie oczekuje się funkcji przyjmującej węższy (Dog) — bo poradzi sobie z każdym psem. To przypisanie z promptu jest typowo BEZPIECZNE dla funkcji z samej kontrawariancji. Osobna sprawa to liberalność TypeScript: dla METOD stosuje BIVARIANCJĘ (wyjątek dla kompatybilności, aktywny także przy strict), czyli dopuszcza też kierunek odwrotny — dlatego przypisanie metody oczekującej Dog do zmiennej typu szerszego przechodzi, i to właśnie ZAWODZI, gdy funkcja dostanie kota. UWAGA: wyjątek dotyczy wyłącznie METOD; WŁAŚCIWOŚCI funkcyjne (property o typie funkcji) przy włączonym `strictFunctionTypes` są sprawdzane ŚCIŚLE, kontrawariantnie. Dlatego nowe API warto pisać jako właściwości funkcyjne, nie metody.""")
]


def fill() -> None:
    register(_T)
