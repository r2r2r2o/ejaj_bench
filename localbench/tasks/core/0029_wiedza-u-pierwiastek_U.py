"""wiedza-u-pierwiastek — Wiedza: liczby, które trzeba policzyć (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wiedza-u-pierwiastek", domain="wiedza", difficulty=5,
             title="Wiedza: liczby, które trzeba policzyć (ultra hard)",
             prompt=(
                 "Bez kalkulatora, ale z uzasadnieniem:\n"
                 "a) Ile sekund ma rok (365 dni) — podaj rząd wielkości z dokładnością "
                 "do dwóch cyfr znaczących?\n"
                 "b) Ile razy więcej jest kombinacji 10-bitowych niż 9-bitowych?\n"
                 "c) Ile wynosi 2^10, 2^20, 2^30?\n"
                 "d) Dlaczego 2^10 ≈ 1000 i co z tego wynika dla przedrostków?"
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["365", "31", "31 536 000", "31536000"],
                 ["3,1", "3.1", "7", "π × 10^7", "pi"],
                 ["2", "dwa razy", "dwukrotnie"],
                 ["1024"],
                 ["1048576", "1 048 576", "1 048 576"],
                 ["1073741824", "1 073 741 824", "1 073 741 824"],
             ]),
             solution=(
                 'a) 365 × 24 × 3600 = 31 536 000 s ≈ 3,2 × 10^7 s (dwie cyfry: 3,2 × 10^7).\n'
                 'b) Dokładnie 2 razy — każdy dodatkowy bit podwaja liczbę kombinacji.\n'
                 'c) 2^10 = 1024, 2^20 = 1 048 576, 2^30 = 1 073 741 824.\n'
                 'd) 2^10 = 1024 ≈ 1000, a 2^20 ≈ 10^6 i 2^30 ≈ 10^9 — dlatego przedrostki '
                 'dziesiętne (k, M, G) są „prawie” potęgami dwójki, a różnica rośnie '
                 'z każdym krokiem (dla Gi różnica to już 7%): stąd rozdzielenie KiB i kB.'
             ),
             expect="3,2×10^7 s; 2×; 1024/1048576/1073741824; 2^10≈10^3 → dwa systemy przedrostków.")
]


def fill() -> None:
    register(_T)
