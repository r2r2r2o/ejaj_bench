"""en-u-register-shift — English: register shift formal ↔ informal (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="en-u-register-shift", domain="angielski", difficulty=5, tags=["statyczna"],
             title="English: register shift formal ↔ informal (ultra hard)",
             prompt=(
                 "Przekształć mail „Hey, so we kinda need the report asap, can you like send it?” "
                 "na wersję formalną i wyjaśnij, co dokładnie zmieniasz."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["dear", "i am writing", "writing to"],
                 ["would", "could you", "kindly", "please"],
                 ["as soon as possible", "at your earliest convenience", "as soon as"],
                 ["kinda", "like", "hey", "filler", "wypełniacz", "wypelniacz", "nieformaln"],
                 ["kontrakcj", "contraction", "i'm", "i am"],
                 ["ton", "rejestr", "register", "formaln", "uprzejm"],
             ]),
             solution=(
                 "Wersja: „Dear [Name], I am writing to request the report at your earliest "
                 "convenience. Could you please send it as soon as possible?” Zmiany: usunięcie "
                 "WYPEŁNIACZY i kolokwializmów („hey”, „kinda”, „like”), które są nieformalne; "
                 "rozwinięcie KONTRAKCJI („I'm” → „I am”); otwarcie przez „Dear” i „I am "
                 "writing to”; prośba przez modalne `Could you` / `Would you` z `please`, co "
                 "podnosi UPRZEJMOŚĆ. „ASAP” zastąpione pełną formą „as soon as possible” albo "
                 "„at your earliest convenience”. Całość zmienia TON i REJESTR z potocznego na "
                 "formalny."
             ),
             expect="Dear/I am writing, could you please, as soon as possible, bez kinda/like, bez kontrakcji.")
]


def fill() -> None:
    register(_T)
