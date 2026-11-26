"""llm-u-kwantyzacja — LLM: kwantyzacja a jakość (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="llm-u-kwantyzacja", domain="llm", difficulty=5, tags=["statyczna"],
             title="LLM: kwantyzacja a jakość (ultra hard)",
             prompt=(
                 "Model 7B w Q4_K_M działa, w Q8 jest mądrzejszy, a w Q2 gubi sens.\n"
                 "a) Co dokładnie robi kwantyzacja i ile bitów na wagę daje Q4?\n"
                 "b) Dlaczego Q2 psuje model bardziej niż wynikałoby z arytmetyki?\n"
                 "c) Ile miejsca zajmie model 7B w Q4 (policz)?\n"
                 "d) Dlaczego Q4_K_M jest kompromisem?"
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["bit", "bitów", "bitow"],
                 ["4 bit", "~4", "cztery bity", "4-bit"],
                 ["7 miliard", "7b", "7 mld", "miliard"],
                 ["3,5", "3.5", "4 gb", "~4", "3,9"],
                 ["błąd", "blad", "outlier", "reprezentacj", "zniekształc", "znieksztalc"],
                 ["k/m", "k-quant", "mieszan", "blok", "grup"],
             ]),
             solution=(
                 'a) Kwantyzacja zapisuje wagi mniejszą liczbą bitów (przybliżenie '
                 'wartości). Q4 to ok. 4 BITY na wagę (plus metadane skali).\n'
                 'b) Q2 nie jest liniowo gorsze, bo przy 2 bitach na wagę przedział '
                 'reprezentowalnych wartości jest bardzo wąski — pojedyncze wartości '
                 'odstające (outliers) rozciągają skalę i psują resztę; błąd kumuluje '
                 'się przez warstwy.\n'
                 'c) 7B × 4 bity = 28 mld bitów = 3,5 GB samych wag (plus narzut: '
                 'skale, embeddingi, więc realnie ~4 GB).\n'
                 'd) Q4_K_M to kompromis: różne bloki mają różne precyzje (K-quant), '
                 'kluczowe warstwy dostają więcej bitów — jakość bliska Q5/Q6 przy '
                 'rozmiarze bliskim Q4.'
             ),
             expect="~4 bity; outliers przy 2 bitach; 7B×4b ≈ 3,5 GB; K-quant miesza precyzje.")
]


def fill() -> None:
    register(_T)
