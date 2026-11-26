"""wzorce-okresowosc — Wykrywanie wzorców: okresowość w danych

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wzorce-okresowosc", domain="wzorce", difficulty=4,
             title="Wykrywanie wzorców: okresowość w danych",
             prompt=("Sprzedaż rośnie od poniedziałku, szczyt w piątek, w weekend spada, "
                     "i tak w kółko co siedem dni. Nazwij typ wzorca, opisz metodę ilościową "
                     "pozwalającą go wykryć (wskaż, na czym polega) i podaj klasę modeli "
                     "prognostycznych, które go uwzględniają."),
             max_tokens=550,
             evaluator=must_have([
                 [["sezonow", "okresow", "cykliczn", "tydzien", "tydzień"]],
                 [["autokorelacj", "korelacj", "fft", "fourier", "spektraln", "lag"]],
                 [["sarima", "sezonow", "holt-winters", "winters", "model"]],
             ]),
             expect="To sezonowość tygodniowa (okres = 7). Wykrycie ilościowo: autokorelacja "
                    "z opóźnieniem 7 (ACF) powinna mieć wyraźny szczyt, ewentualnie FFT/periodogram. "
                    "Model: SARIMA z sezonem 7, Holt-Winters (metoda sezonowa) lub model z cechami "
                    "dnia tygodnia.",
             solution="Wzorzec to sezonowość o okresie 7 (tydzień). Wykrywanie: ACF/autokorelacja "
                      "na lag 7 (szczyt), periodogram/FFT. Do prognozy: SARIMA(.,7) albo "
                      "Holt-Winters sezonowy, lub regresja z cechami dnia tygodnia. Ważne: "
                      "trend i sezonowość modelować osobno.")
]


def fill() -> None:
    register(_T)
