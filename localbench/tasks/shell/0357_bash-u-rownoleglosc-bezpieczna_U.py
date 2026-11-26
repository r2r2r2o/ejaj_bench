"""bash-u-rownoleglosc-bezpieczna — Bash: 500 zadań równolegle bez zabicia maszyny (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bash-u-rownoleglosc-bezpieczna", domain="bash", difficulty=5, tags=["statyczna"],
             title="Bash: 500 zadań równolegle bez zabicia maszyny (ultra hard)",
             prompt=(
                 "Masz 500 pozycji do przetworzenia i chcesz wykorzystać wiele rdzeni, ale nie "
                 "przeciążyć systemu. Zaprojektuj rozwiązanie i wskaż ryzyka."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["xargs", "parallel", "gnu parallel", "-p", "jobs"],
                 ["limit", "współbieżnoś", "wspolbieznos", "max-procs", "ile naraz", "pula"],
                 ["spacj", "spacja", "null", "-0", "print0", "cytowan"],
                 ["kod wyjścia", "status", "błąd", "blad", "nie zgin", "zbierz"],
                 ["log", "wyjście", "wyjscie", "wynik", "wyniki", "plik"],
                 ["pamięć", "pamiec", "ram", "io", "dysk", "obciąż", "obciaz"],
             ]),
             solution=(
                 "Użyć `xargs -P N` (albo GNU `parallel`) jako puli o LIMICIE WSPÓŁBIEŻNOŚCI — "
                 "zadania idą partiami po `-P` naraz, a nie 500 procesów na raz. Argumenty "
                 "przekazywać przez `-0`/`print0`, bo nazwy ze SPACJĄ inaczej się rozjadą. Trzeba "
                 "zbierać KOD WYJŚCIA każdego zadania (xargs zwraca 123, gdy któreś padło) i pisać "
                 "LOG/wyniki do osobnych plików — inaczej wyjścia się przeplatają. Ryzyka: "
                 "przeciążenie PAMIĘCI i I/O przy zbyt dużym `-P`, brak limitu czasu zawiesza "
                 "całą pulę."
             ),
             expect="xargs -P / parallel + limit, -0 dla spacji, zbiór kodów i logów; pilnuj RAM i I/O.")
]


def fill() -> None:
    register(_T)
