# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=debug-v-stan-wspoldzielony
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
"""debug-v-stan-wspoldzielony — Debug: dwie funkcje psują sobie dane (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="debug-v-stan-wspoldzielony", domain="debug", level=5, tags=["statyczna"],
             title="Debug: dwie funkcje psują sobie dane (very hard)",
             prompt=(
                 "Wywołanie funkcji pomocniczej zmienia listę wywołującego, choć „nie powinno”. "
                 "Jak znaleźć sprawcę i jak zapobiec na przyszłość?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["ta sama referencja", "ta samą referencję", "współdziel", "wspoldziel", "alias", "nie kopia"],
                 ["mutacj", "mutuje", "modyfikuje w miejscu", "in place", "append", "sort("],
                 ["kopia", "copy", "deepcopy", "list(", "tuple("],
                 ["id(", "identyfik", "referencj", "operator is", "ta sama referencja"],
                 ["kontrakt", "dokumentacj", "dokumentuj", "typy niemutowaln", "nie mutuj"],
             ]),
             solution=(
                 "Najczęściej to ALIAS: funkcja dostała TĘ SAMĄ REFERENCJĘ (nie kopię), więc "
                 "MUTUJE dane wołującego w miejscu (`append`, `sort`, przypisanie do elementu). "
                 "Diagnostyka: porównać `id()` przed i po, sprawdzić, czy argument nie jest tym "
                 "samym obiektem co źródło. Poprawka: pracować na KOPII (`copy()`, `deepcopy`) "
                 "albo w ogóle nie mutować (zwracać nową kolekcję). Docelowo: KONTRAKT w "
                 "dokumentacji i typy NIEMUTOWALNE tam, gdzie się da."
             ),
             expect="""Alias + mutacja w miejscu; kopiuj lub nie mutuj, dokumentuj kontrakt.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kopia, copy, deepcopy, list(, tuple(, id(, identyfik, referencj, operator is, ta sama referencja.""")
]


def fill() -> None:
    register(_T)
