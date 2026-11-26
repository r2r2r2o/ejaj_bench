"""fil-h-rozum-kant — Epistemologia: syntetyczne a priori

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="fil-h-rozum-kant", domain="filozofia", difficulty=3, tags=["edge"],
             title="Epistemologia: syntetyczne a priori",
             prompt=("Kant twierdził, że 7 + 5 = 12 jest syntetyczne a priori. "
                     "Co wynika z dowodliwości tego twierdzenia w arytmetyce Peano, "
                     "a czego nie rozstrzyga ona o analityczności?"),
             max_tokens=500,
             evaluator=must_have([["aksjomat"], ["jest dowodliw", "można dowieść", "mozna dowiesc", "wynika z aksjomat"],
                                  ["analityczn"], ["definicj", "filozof", "sporn"]]),
             solution="W arytmetyce Peano to twierdzenie jest DOWODLIWE. Samo to nie rozstrzyga ANALITYCZNOŚCI: zależy ona od DEFINICJI i filozofii matematyki, w tym statusu aksjomatów.",
             expect="Dowodliwość w PA nie rozstrzyga filozoficznej analityczności.")
]


def fill() -> None:
    register(_T)
