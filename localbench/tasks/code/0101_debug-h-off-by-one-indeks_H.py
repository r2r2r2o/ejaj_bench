# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=debug-h-off-by-one-indeks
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
"""debug-h-off-by-one-indeks — Debug: pętla gubi ostatni element (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="debug-h-off-by-one-indeks", domain="debug", level=4, tags=["edge", "statyczna"],
             title="Debug: pętla gubi ostatni element (hard)",
             prompt=(
                 "Pętla `for i in range(len(xs) - 1)` nie przetwarza ostatniego elementu. Jak "
                 "rozpoznać ten wzorzec i gdzie jeszcze się pojawia?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['górna granica', 'gorna granica', 'granica otwarta', 'wyłączny', 'wylaczny', 'exclusive'],
                 ['o jeden', 'jeden element', 'jeden indeks', 'za wcześnie', 'za wczesnie'],
                 ['enumerate', 'zip', 'bez indeksu', 'iterator', 'iteracja po elementach'],
                 ['len(xs)', 'len(', 'pełna długość', 'pelna dlugosc', 'bez odejmowania'],
             ]),
             solution=(
                 "`len(xs) - 1` kończy pętlę o JEDEN indeks za wcześnie — to klasyczny "
                 "OFF-BY-ONE: przy `range` potrzebujesz `len(xs)`, bo górna granica jest "
                 "otwarta. Ten sam wzorzec pojawia się przy `xs[i - 1]`, przy wycinaniu "
                 "`[:-1]` (świadome pominięcie OSTATNIEGO) i przy dzieleniu przedziałów. "
                 "Najczęściej lepiej w ogóle nie liczyć INDEKSÓW: `enumerate`/`zip`."
             ),
             expect="""len(xs)-1 gubi ostatni element (range jest otwarty); lepiej enumerate/zip.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: górna granica, gorna granica, granica otwarta, wyłączny, wylaczny, exclusive, o jeden, jeden element, jeden indeks, za wcześnie, za wczesnie.""")
]


def fill() -> None:
    register(_T)
