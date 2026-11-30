# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kt-u-anulowanie-pracy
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
"""kt-u-anulowanie-pracy — Kotlin: anulowane zadanie dalej pracuje i pisze do bazy

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kt-u-anulowanie-pracy", domain="kotlin", level=6,
             title="Kotlin: anulowane zadanie dalej pracuje i pisze do bazy",
             prompt=(
                 "Zadanie anulowane przez użytkownika nie kończy się: dalej wysyła żądania i "
                 "zapisuje dane. Opisz, jak działa anulowanie w tym modelu współbieżności i jak "
                 "zaprojektować pracę, która naprawdę się zatrzymuje."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["współprac", "wspolprac", "kooperacyjn", "punkt kontroln", "sprawdza", "sprawdzenie", "flaga"],
                 ["zawieszaln", "suspend", "wstrzym", "cancel", "anulow"],
                 ["wychwy", "przechwyc", "catch", "połknięt", "polkniet", "nie rzucaj ponownie", "wyjątek"],
                 ["blokuj", "synchroniczn", "nie da się przerwać", "nie da sie przerwac", "przerwanie", "transakcj"],
                 ["sprząt", "sprzat", "finally", "zwolnij", "zasob", "zasob", "zamknij", "posprzątaj", "posprzataj"],
             ]),
             solution=(
                 "Anulowanie jest WSPÓŁPRACUJĄCE (kooperacyjne): ustawia stan, ale kod musi "
                 "SAM sprawdzić anulowanie. Sprawdzają je funkcje ZAWIASZALNE w punktach "
                 "wstrzymania, więc pętla obliczeniowa bez wstrzymań NIE ZAUWAŻY anulowania — "
                 "trzeba w niej jawnie sprawdzać stan (punkt KONTROLNY). Drugi problem: praca "
                 "BLOKUJĄCA (synchroniczne operacje wejścia–wyjścia, długie wywołanie "
                 "biblioteki) też nie da się przerwać, bo nie ma punktu wstrzymania. Trzeci, "
                 "najgorszy: WYCHWYCENIE wyjątku anulowania i POŁKNIĘCIE go — wtedy zadanie "
                 "uważa, że wszystko w porządku, i leci dalej. Zasady: nie łapać wyjątku "
                 "anulowania (albo rzucić ponownie po SPRZĄTANIU), sprzątać w bloku "
                 "wykonywanym zawsze (finally/odpowiednik), a zapisy robić idempotentnie, żeby "
                 "przerwanie w połowie nie zostawiło niespójności."
             ),
             expect="""Anulowanie kooperacyjne, punkty kontrolne w pętli, nie połykać wyjątku, sprzątanie w finally.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wychwy, przechwyc, catch, połknięt, polkniet, nie rzucaj ponownie, wyjątek, blokuj, synchroniczn przerwać przerwac, przerwanie, transakcj.""")
]


def fill() -> None:
    register(_T)
