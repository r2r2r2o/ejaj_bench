"""stat-pulapka-ekstrapolacja — Pułapka: regresja i ekstrapolacja

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="stat-pulapka-ekstrapolacja", domain="statystyka", difficulty=3, lang="pl", tags=["edge"],
         title="Pułapka: regresja i ekstrapolacja",
         prompt=("Model liniowy dopasowany do lat 2015-2025 przewiduje sprzedaż na 2035. Dlaczego wynik bywa "
                 "bezsensowny? Podaj dwa powody i jedno zabezpieczenie."),
         max_tokens=400,
         evaluator=kw([("zakres", ["ekstrapolac", "poza zakres", "zakres", "nie widział", "trend"]),
                       ("nieliniowość", ["nielini", "krzyw", "nasyc", "zmian", "rynek", "sezon"]),
                       ("zabezpieczenie", ["przedział", "przedzial", "walidac", "holdout", "backtest", "ogranicz"])]),
         expect="Ekstrapolacja poza zakres danych jest obciążona (trend może się odwrócić/nasycić), a model liniowy "
                "nie zna struktury rynku. Zabezpieczenie: raportuj przedziały ufności i waliduj poza próbą (backtest), "
                "albo ogranicz horyzont prognozy.")
]


def fill() -> None:
    register(_T)
