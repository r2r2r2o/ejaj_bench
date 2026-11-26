"""stat-korelacja — Pułapka: korelacja ≠ przyczynowość

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="stat-korelacja", domain="statystyka", difficulty=3, lang="pl", title="Pułapka: korelacja ≠ przyczynowość",
         prompt=("Współczynnik korelacji Pearsona między sprzedażą lodów a utonięciami wynosi 0,85. Jak to "
                 "interpretować i co jest zmienną zakłócającą? Podaj 3 kluczowe punkty."),
         max_tokens=400,
         evaluator=kw([("korelacja nie przyczynowość", ["nie oznacza", "nie dowodzi", "korelacj", "przyczynow"]),
                       ("zmienna zakłócająca", ["zakłócaj", "zaklocaj", "temperatur", "upal", "lato"]),
                       ("ograniczenie pomiaru", ["obserwacyjn", "eksperyment", "randomiz", "losow"])]),
         expect="Silna dodatnia korelacja liniowa nie dowodzi przyczynowości. Zmienna zakłócająca: "
                "temperatura; w upał częściej kupuje się lody i częściej pływa.")
]


def fill() -> None:
    register(_T)
