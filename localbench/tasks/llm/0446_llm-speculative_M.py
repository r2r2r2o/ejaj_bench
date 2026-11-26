"""llm-speculative — LLM: speculative decoding

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-speculative", domain="llm", difficulty=3, lang="pl", title="LLM: speculative decoding",
         prompt=("Na czym polega speculative decoding? Kiedy przynosi zysk, a kiedy szkodzi? "
                 "Odpowiedź w maksymalnie 4 zdaniach."),
         max_tokens=400,
         evaluator=kw([("draft", ["draft", "projekt", "mały model", "maly model", "asysten", "spekul"]),
                       ("weryfikacja", ["weryfik", "sprawdz", "akcept", "odrzuc", "równolegle", "rownolegle"]),
                       ("zysk", ["zgodn", "podobn", "trafnoś", "trafnos", "akceptac"]),
                       ("strata", ["odrzucan", "niska trafnoś", "niska trafnos", "gorszy draft", "obciąż", "obciaz",
                                  "szkodzi", "nie opłaca", "nie oplaca", "mniej trafn", "słabo trafia"])]),
         expect="Mały model (draft) generuje kilka tokenów, a duży weryfikuje je jednym przejściem równolegle, "
                "akceptując zgodne. Zysk rośnie, gdy draft trafia (wysoka akceptacja, podobny rozkład). "
                "Szkodzi, gdy draft jest nietrafny (dużo odrzuceń, dodatkowy koszt) lub gdy wąskim gardłem "
                "jest pamięć, nie moc obliczeniowa.")
]


def fill() -> None:
    register(_T)
