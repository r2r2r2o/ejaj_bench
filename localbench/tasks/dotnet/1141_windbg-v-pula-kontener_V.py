# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=windbg-v-pula-kontener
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
"""windbg-v-pula-kontener — WinDbg: proces znika bez zapisu w logach aplikacji

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="windbg-v-pula-kontener", domain="windbg", level=5,
             tags=["statyczna"],
             title="WinDbg: proces znika bez zapisu w logach aplikacji",
             prompt=(
                 "Aplikacja w kontenerze uruchamia się ponownie bez śladu w logach. Opisz, jak "
                 "ustalić, czy problem jest w aplikacji, czy poza nią — na co patrzeć: kod "
                 "wyjścia i sygnał, limity pamięci oraz dziennik gospodarza — i jakie dane trzeba "
                 "zabezpieczyć, żeby nie zginęły razem z procesem."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["status", "zakończ", "przerw", "sygnal"],
                 ["oom", "zabity", "zabici", "wyczerpan", "przekrocz"],
                 ["sterown", "systemow", "host", "warstw"],
                 ["zrzut", "dump", "konfiguracj", "włącz", "wlacz", "poza kontener"],
             ]),
             solution=(
                 "Najpierw KOD WYJŚCIA/STATUS i SYGNAŁ: gwałtowne zakończenie bez wpisu zwykle "
                 "znaczy, że proces został ZABITY z zewnątrz, a nie że sam się zakończył — typowo "
                 "przez LIMIT PAMIĘCI (OOM) albo RESTART zarządzany przez środowisko. Dane "
                 "potrzebne: LOGI oraz DZIENNIK ZDARZEŃ na poziomie SYSTEMU (nie tylko "
                 "aplikacji), metryki zużycia PAMIĘCI na tle LIMITU, oraz ZRZUT/DANE zapisane na "
                 "zewnątrz, bo plik "
                 "wewnątrz kontenera ginie razem z nim. Wniosek: brak wpisu w LOG-u aplikacji to "
                 "sygnał, że patrzy się na złą warstwę — najpierw ustalić, kto zakończył proces, "
                 "potem szukać przyczyny w kodzie."
             ),
             expect="""Kod wyjścia/sygnał, limity pamięci OOM, logi gospodarza; zrzuty zapisywać poza kontenerem.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: sterown, systemow, host, warstw.""")
]


def fill() -> None:
    register(_T)
