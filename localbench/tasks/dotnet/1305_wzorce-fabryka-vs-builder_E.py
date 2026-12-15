# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wzorce-fabryka-vs-builder
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""wzorce-fabryka-vs-builder — Factory Method vs Builder — co wybrać

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wzorce-fabryka-vs-builder", domain="wzorce", kind="text", level=2,
             tags=["statyczna"],
             title="Factory Method vs Builder — co wybrać",
             prompt=("Porównaj dwa wzorce kreacyjne: jeden tworzy jeden z kilku typów obiektów "
                     "w jednym kroku, drugi składa obiekt z wielu opcjonalnych części. Podaj nazwy "
                     "obu wzorców i wyjaśnij, kiedy drugi jest lepszy — z konkretnym przykładem "
                     "obiektu, który ma wiele opcjonalnych ustawień."),
             max_tokens=900,
             evaluator=must_have([
                 [["factory", "fabryk"]],
                 [["builder", "budownicz"]],
                 # „opcjonaln" i „krok" SĄ w treści zadania — punkt musi wymagać nazwy
                 # problemu (teleskop konstruktorów), nie powtórzenia słów z promptu
                 [["teleskop", "konstruktor z wieloma", "8 argument", "ośmiu argument",
                   "duzo argument", "wielu argument"]],
                 [["build()", "fluent", "łańcuch wywoła", "lancuch wywola", "krok po kroku"]],
             ]),
             expect="Factory Method tworzy obiekt jednym wywołaniem, ukrywając wybór klasy. Builder "
                    "składa obiekt krok po kroku i sprawdza się przy wielu opcjonalnych parametrach "
                    "(np. `HttpRequestBuilder().WithUrl().WithHeader().WithTimeout().Build()`) — "
                    "unika „teleskopu konstruktorów” i łańcuchów nulli.",
             solution="Fabryka: jedno wywołanie, wybór implementacji po parametrze. Builder: budowa "
                      "krok po kroku (fluent), idealny przy wielu opcjonalnych polach — zamiast "
                      "konstruktora z 8 argumentami. Dodatkowo Build() może walidować kompletność. "
                      "Przykład: żądanie HTTP z opcjonalnymi nagłówkami, limitem czasu i ponowieniami — "
                      "`HttpRequestBuilder().WithUrl(u).WithHeader(h).WithTimeout(5).Build()`.")
]


def fill() -> None:
    register(_T)
