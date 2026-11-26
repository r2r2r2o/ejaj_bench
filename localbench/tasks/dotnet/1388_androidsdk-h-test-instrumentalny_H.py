"""androidsdk-h-test-instrumentalny — Android SDK: testy jednostkowe nie widzą klasy z Androida

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-h-test-instrumentalny", domain="androidsdk", difficulty=3,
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
             expect="Stub-y w android.jar vs framework na urządzeniu; Robolectric albo wydzielenie logiki.")
]


def fill() -> None:
    register(_T)
