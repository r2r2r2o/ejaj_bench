"""tool-u-cykl-zycia-kontenera — Narzędzia: kontener kończy pracę zaraz po starcie

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="tool-u-cykl-zycia-kontenera", domain="narzedzia", difficulty=5,
             title="Narzędzia: kontener kończy pracę zaraz po starcie",
             prompt=(
                 "Kontener z aplikacją zatrzymuje się po sekundzie z kodem zero, choć na maszynie "
                 "ten sam program działa dalej. Wyjaśnij i popraw."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["pid 1", "proces główn", "entrypoint", "cmd"],
                 ["tło", "daemon", "w tle", "fork"],
                 ["pierwszym planie", "foreground", "nie odłącza"],
                 ["sygnał", "sigterm", "przekazywan", "obsług"],
                 ["log", "dziennik", "śledź", "śledzeni"],
             ]),
             solution=(
                 "Kontener żyje tak długo, jak jego PROCES GŁÓWNY (PID 1). Jeśli polecenie startowe "
                 "uruchamia program W TLE (daemon) albo skrypt kończy się po starcie usługi, "
                 "proces główny wychodzi i kontener gaśnie. Poprawka: uruchamiać proces PIERWSZYM "
                 "PLANIE, bez odłączania, albo użyć NADZORCY/init-a, który zostaje na czele. Druga "
                 "sprawa to SYGNAŁY: proces główny musi je PRZEJMOWAĆ i przekazywać, inaczej "
                 "zatrzymanie kończy się twardym ubicem bez porządnego zamknięcia. Trzecia: LOGI "
                 "muszą iść na wyjście standardowe, bo inaczej ich nie widać; przy wielu procesach "
                 "potrzebny jest wspólny strumień."
             ),
             expect="PID 1 = proces główny w foreground; sygnały i logi na stdout.")
]


def fill() -> None:
    register(_T)
