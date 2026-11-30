# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=androidsdk-h-test-instrumentalny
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
"""androidsdk-h-test-instrumentalny — Android SDK: testy jednostkowe nie widzą klasy z Androida

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-h-test-instrumentalny", domain="androidsdk", level=4,
             tags=["edge", "statyczna"],
             title="Android SDK: testy jednostkowe nie widzą klasy z Androida",
             prompt=(
                 "Test jednostkowy uruchamiany lokalnie nie widzi klasy z frameworku Androida "
                 "i kończy się wyjątkiem o braku metody. Testy na urządzeniu przechodzą. "
                 "Wyjaśnij źródło różnicy i podaj dwa sposoby rozwiązania."
             ),
             max_tokens=600,
             evaluator=must_have([
                 # „lokalnie", „urządzenie" i „instrument" są w treści zadania — punkt
                 # musi wymagać MECHANIZMU (stub-y, framework) i konkluzji, nie nazw z promptu
                 ["stub", "atrap", "zaślepk", "zaslepk", "pust", "nie maja implementacj",
                  "nie mają implementacj", "rzucaja wyjatek", "rzucają wyjątek"],
                 ["jvm", "maszyn wirtualn", "zwyklej jvm", "zwykłej jvm", "host"],
                 ["prawdziw framework", "prawdziwy framework", "frameworkiem", "na urzadzeniu dziala",
                  "na urządzeniu działa", "emulator"],
                 ["mockito", "mock", "robolectric", "shadow", "wydziel", "interfejs"],
             ]),
             solution=(
                 "Testy JEDNOSTKOWE działają na zwykłej JVM, a biblioteka android.jar użyta do "
                 "kompilacji zawiera tylko STUB-y (ZAŚLEPKI) — metody rzucają wyjątek zamiast "
                 "działać. Testy INSTRUMENTALNE jadą na URZĄDZENIU/EMULATORZE z prawdziwym "
                 "frameworkiem, więc przechodzą. Rozwiązania: (1) uruchomić kod na prawdziwym "
                 "frameworku — Robolectric (SHADOW) albo test INSTRUMENTALNY; (2) WYDZIELIĆ "
                 "logikę do klas niezależnych od Androida i testować MOCK-ami (Mockito) — to "
                 "zdrowsze, bo test jest szybki i nie wymaga urządzenia."
             ),
             expect="""Stub-y w android.jar vs framework na urządzeniu; Robolectric albo wydzielenie logiki.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: jvm, maszyn wirtualn, zwyklej jvm, zwykłej jvm, host, prawdziw framework, prawdziwy framework, frameworkiem, na urzadzeniu dziala, na urządzeniu działa, emulator.""")
]


def fill() -> None:
    register(_T)
