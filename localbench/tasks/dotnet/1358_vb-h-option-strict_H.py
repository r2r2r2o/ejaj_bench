# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vb-h-option-strict
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""vb-h-option-strict — VB.NET: Option Strict i zawężanie typów

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-h-option-strict", domain="vbnet", level=4, tags=["edge", "statyczna"],
             title="VB.NET: Option Strict i zawężanie typów",
             prompt=(
                 "Plik VB.NET ma na górze `Option Strict Off`. Kod przypisuje wynik funkcji "
                 "zwracającej `Object` do zmiennej `Integer` i działa, dopóki nie trafi tam napis. "
                 "Wyjaśnij, co się wtedy stanie i jak to naprawić."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["invalidcastexception", "invalidcast", "cast"],
                 ["konwersj", "conversion", "cint", "ctype"],
                 ["opcja strict", "option strict on", "strict on"],
                 ["późn", "late bind", "wczesn", "early bind"],
                 ["runtime", "w czasie wykonania", "wykonani"],
             ]),
             solution=(
                 "Przy `Option Strict Off` kompilator wstawia KONWERSJĘ w czasie wykonania "
                 "(late binding), więc błąd nie wychodzi przy kompilacji — dopiero w RUNTIME "
                 "pojawia się `InvalidCastException`, gdy w Object jest napis. Naprawa: włączyć "
                 "`Option Strict On` (early binding, sprawdzanie w kompilacji) i jawnie konwertować "
                 "przez `CInt`/`CType`/`Integer.TryParse`, obsługując przypadek niepowodzenia. "
                 "Wtedy błąd typu widać od razu, a nie po wdrożeniu."
             ),
             expect="InvalidCastException w runtime; Option Strict On + jawna konwersja.")
]


def fill() -> None:
    register(_T)
