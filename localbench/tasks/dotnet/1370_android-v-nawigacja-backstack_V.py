# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=android-v-nawigacja-backstack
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
"""android-v-nawigacja-backstack — Android: stos nawigacji po powiadomieniu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-v-nawigacja-backstack", domain="android", level=5,
             tags=["statyczna"],
             title="Android: stos nawigacji po powiadomieniu",
             prompt=(
                 "Po kliknięciu powiadomienia otwiera się ekran szczegółów, a przycisk wstecz "
                 "zamyka całą aplikację zamiast wrócić do listy. Wyjaśnij przyczynę i podaj dwa "
                 "poprawne rozwiązania."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["stos", "back stack", "backstack", "stos nawigacj"],
                 ["pusty", "brak wpis", "nie ma listy", "nie zbudowan"],
                 ["taskstackbuilder", "task stack", "syntetyczn", "synthetic", "parent activity"],
                 ["deeplink", "deep link", "nawigacj", "nav graph", "graph"],
                 ["flag", "clear_task", "reorder", "nowe zadanie"],
             ]),
             solution=(
                 "Powiadomienie startuje ekran bezpośrednio, więc BACK STACK jest PUSTY — nie ma "
                 "na nim listy, do której można wrócić, a wstecz zamyka zadanie. Rozwiązanie "
                 "pierwsze: TASKSTACKBUILDER (albo atrybut PARENT ACTIVITY z syntetycznym stosem) "
                 "buduje STOS nadrzędny, więc wstecz prowadzi przez listę. Drugie: DEEP LINK w "
                 "NAV GRAPH z zadeklarowanym stosem — nawigacja odtwarza ścieżkę. Można też użyć "
                 "FLAG typu CLEAR_TASK, ale sam FLAG nie zbuduje brakujących ekranów."
             ),
             expect="""Pusty back stack; TaskStackBuilder, parent activity albo deep link z grafem.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: flag, clear_task, reorder, nowe zadanie.""")
]


def fill() -> None:
    register(_T)
