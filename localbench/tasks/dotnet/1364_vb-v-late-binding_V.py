# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vb-v-late-binding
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
"""vb-v-late-binding — VB.NET: późne wiązanie i nazwa metody

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-v-late-binding", domain="vbnet", tags=["statyczna"], level=5,
             title="VB.NET: późne wiązanie i nazwa metody",
             prompt=(
                 "Kod wywołuje metodę na zmiennej typu Object i działa, ale po zmianie nazwy metody "
                 "błąd pojawia się dopiero u klienta. Opisz mechanizm i poprawkę."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["late binding", "późn"],
                 ["reflection", "refleksj"],
                 ["runtime", "w czasie wykonania"],
                 ["option strict on", "wczesn", "early"],
                 ["interfejs", "siln typowan", "deklaracj"],
             ]),
             solution=(
                 "Na zmiennej typu Object kompilator nie zna typu, więc stosuje LATE BINDING: nazwa "
                 "metody jest rozwiązywana w RUNTIME przez REFLEKSJĘ. Zmiana nazwy nie jest więc "
                 "błędem kompilacji — wychodzi dopiero w czasie wykonania, u klienta. Poprawka: "
                 "`Option Strict On` wymusza EARLY BINDING i wyłapuje literówkę przy budowaniu. "
                 "Docelowo zmienną zadeklarować jako INTERFEJS albo konkretny typ (silne typowanie), "
                 "a jeśli późne wiązanie jest konieczne — opakować wywołanie w `Try/Catch` i "
                 "sprawdzać `Type.GetMember` przed wywołaniem."
             ),
             expect="""Late binding przez refleksję; Option Strict On i interfejs dają early binding.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: runtime, w czasie wykonania.""")
]


def fill() -> None:
    register(_T)
