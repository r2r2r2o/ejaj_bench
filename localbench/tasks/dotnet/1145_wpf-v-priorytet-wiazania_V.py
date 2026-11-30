# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wpf-v-priorytet-wiazania
# verifier_kind=consistency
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
"""wpf-v-priorytet-wiazania — WPF: ustawiona w kodzie wartość nie nadpisuje tej z widoku

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wpf-v-priorytet-wiazania", domain="wpf", level=5,
             tags=["statyczna"],
             title="WPF: ustawiona w kodzie wartość nie nadpisuje tej z widoku",
             prompt=(
                 "Kod ustawia właściwość elementu, ale na ekranie zostaje wartość inna, choć w "
                 "debuggerze widać wpisanie nowej. Wyjaśnij, dlaczego tak się dzieje, i jak "
                 "świadomie ustalać, która wartość wygrywa."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["priorytet", "kolejnośc", "kolejnosc", "ważniej", "wazniej", "pierwszeństw", "pierwszenstw"],
                 ["lokaln", "ustawion", "kod", "przypisan", "bezpośredn"],
                 ["wiązan", "zwiazan", "binding", "źródł", "zrodl", "zasob", "styl", "wyzwalacz"],
                 ["wyczyś", "wyczys", "usun", "nadpisz", "nadpisan", "jawn", "clearvalue", "setcurrentvalue"],
             ]),
             solution=("Priorytet dependency property może sprawić, że animacja lub coercion "
                       "przesłania lokalną wartość. Lokalny Binding ma ten sam priorytet co "
                       "wartość ustawiona w kodzie przez SetValue: takie przypisanie zastępuje "
                       "lokalne wiązanie, a nie jest przez nie przesłaniane. Aby zachować Binding, "
                       "zmień źródło albo użyj SetCurrentValue; ClearValue usuwa lokalną wartość. "
                       "Sprawdź diagnostycznie źródło wartości i aktywne animacje oraz styl."),
             expect="""Animacja/coercion mogą przesłaniać lokalną wartość; SetValue zastępuje lokalny Binding, SetCurrentValue zachowuje źródło.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: priorytet, kolejnośc, kolejnosc, ważniej, wazniej, pierwszeństw, pierwszenstw.""")
]


def fill() -> None:
    register(_T)
