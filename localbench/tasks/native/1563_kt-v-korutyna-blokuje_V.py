# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kt-v-korutyna-blokuje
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
"""kt-v-korutyna-blokuje — Kotlin: współprogram wstrzymuje cały wątek

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kt-v-korutyna-blokuje", domain="kotlin", level=5,
             title="Kotlin: współprogram wstrzymuje cały wątek",
             prompt=(
                 "Po dodaniu oczekiwania wewnątrz lekkiego zadania asynchronicznego ekran "
                 "przestał reagować, choć całość miała być lekka. Wyjaśnij, gdzie leży błąd, i "
                 "jak odróżnić oddanie sterowania od zajęcia zasobu na czas oczekiwania."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["wstrzym", "zawiesz", "suspend", "nie blokuje", "oddaje wątek", "odda wątek"],
                 ["sen", "sleep", "blokuj", "zajmuje wątek", "czeka wątek", "zatrzymuje wątek"],
                 ["dyspozytor", "dispatcher", "pula", "wątk", "watek", "io", "main"],
                 ["przełącz", "kontekst", "zawoalowan", "bibliotek", "zewnętrzn", "zewnetrzn", "synchroniczn"],
             ]),
             solution=(
                 "WSTRZYMANIE oddaje WĄTEK dyspozytorowi, a BLOKOWANIE go zajmuje. Jeśli w "
                 "środku współprogramu użyto usypiania wątku albo synchronicznego wywołania "
                 "blokującego (z biblioteki bez wariantu zawieszalnego), wątek z PULI zostaje "
                 "zatrzymany i nie obsłuży innych współprogramów — przy dyspozytorze głównym "
                 "zamarza interfejs. Poprawnie: używać funkcji ZAWIASZALNYCH (odpowiedniki "
                 "opóźnienia), a pracę blokującą jawnie przenieść na dyspozytor przeznaczony do "
                 "wejścia–wyjścia (IO) albo na osobną pulę. Diagnostyka: ślad stosu pokazuje "
                 "wątek czekający w funkcji synchronicznej. Uwaga: przełączanie kontekstu też "
                 "kosztuje, więc nie wszystko ma być zawieszalne — chodzi o to, by blokowania "
                 "nie było na wątku, który musi być responsywny."
             ),
             expect="Wstrzymanie oddaje wątek, sleep/synchroniczne blokuje; dyspozytor IO i funkcje zawieszalne.")
]


def fill() -> None:
    register(_T)
