"""hurtownia-v-fakt-bez-faktu — Hurtownia: zdarzenie bez miary (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="hurtownia-v-fakt-bez-faktu", domain="hurtownia", difficulty=4, tags=["statyczna"],
             title="Hurtownia: zdarzenie bez miary (very hard)",
             prompt=(
                 "Chcesz raportować samo wystąpienie zdarzenia (np. wizyta na stronie), bez żadnej "
                 "kwoty. Jak to zamodelować w tabeli faktów i na co uważać przy zliczaniu?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["fakt bez miar", "factless", "bez miar", "bez miary"],
                 ["liczb", "count", "zlicz", "zliczaj"],
                 ["ziarn", "grain", "jeden wiersz", "jeden rekord"],
                 ["duplikat", "zdublow", "podwójn", "podwojn", "unikatow", "unikaln"],
                 ["distinct", "odrębn", "odrebn", "unikaln"],
             ]),
             solution=(
                 "To tabela faktów bez miar (factless fact table): jeden wiersz = jedno zdarzenie, "
                 "same klucze obce do wymiarów. Miary nie ma, więc raportuje się przez zliczanie "
                 "wierszy (`COUNT(*)`). Uwaga na dublowanie: jeśli ziarno nie jest unikalne "
                 "(np. wielokrotne odsłony liczone podwójnie przy złym joinie), lepiej liczyć "
                 "`COUNT(DISTINCT klucz)` — inaczej liczby są zawyżone."
             ),
             expect="Factless fact + COUNT(*); przy możliwych duplikatach COUNT(DISTINCT).")
]


def fill() -> None:
    register(_T)
