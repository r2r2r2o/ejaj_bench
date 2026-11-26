"""wnios-zakres-zmiennych — Wnioskowanie: co wynika z ograniczonego zakresu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wnios-zakres-zmiennych", domain="wnioskowanie", difficulty=4,
             title="Wnioskowanie: co wynika z ograniczonego zakresu",
             prompt=("Wiemy, że dla każdej liczby rzeczywistej x zachodzi f(x) = f(−x) oraz "
                     "f(x) ≥ 0. Trzy osoby podają wnioski:\n"
                     "I.  wartość w zerze musi być zerem;\n"
                     "II. funkcja musi być rosnąca;\n"
                     "III. wartość w zerze jest co najmniej zerem.\n"
                     "Wskaż numer rzymski wniosku, który wynika ZAWSZE, uzasadnij go i odrzuć dwa "
                     "pozostałe, podając przykład funkcji spełniającej założenia, a łamiącej wniosek."),
             max_tokens=1000,
             evaluator=must_have([
                 # numer rzymski jest w treści — wymagamy UZASADNIENIA
                 [["trzeci wniosek", "wniosek iii", "iii jest", "iii wynika",
                   "iii: ", "trzecia jest"]],
                 # własność funkcji, której prompt NIE nazywa
                 [["parzyst", "symetr"]],
                 [["nie musi", "nie wynika", "moze byc", "może być", "fałsz",
                   "falszyw", "podważ", "obal"]],
             ]),
             expect="Zawsze wynika (C): f(0) ≥ 0, bo warunek f(x) ≥ 0 dotyczy każdego x, także 0. "
                    "(A) nie wynika — f(0) może być np. 5 (f(x) = x² + 5 jest parzysta i nieujemna). "
                    "(B) nie wynika — funkcja parzysta nie może być rosnąca na całej prostej "
                    "(kontrprzykład: f(x) = x²).",
             solution='Poprawny jest wniosek III: f(0) ≥ 0 wynika wprost z f(x) ≥ 0 dla każdego x, także dla zera. I odpada: funkcja f(x) = x² + 5 jest PARZYSTA i nieujemna, a f(0) = 5, więc wartość w zerze nie MUSI być zerem. II odpada: każda funkcja parzysta jest SYMETRYCZNA względem osi OY, więc NIE MOŻE być ściśle rosnąca na całej osi — kontrprzykład f(x) = x².')
]


def fill() -> None:
    register(_T)
