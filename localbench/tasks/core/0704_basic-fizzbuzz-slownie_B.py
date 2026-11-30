# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-fizzbuzz-slownie
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":1000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""basic-fizzbuzz-slownie — Programowanie: FizzBuzz słownie

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-fizzbuzz-slownie", domain="programowanie", level=1, lang="pl", title="Programowanie: FizzBuzz słownie",
         prompt=("Czym jest FizzBuzz i jaka liczba zastępowana jest słowem `Fizz`? Dwa zdania."),
         max_tokens=250, evaluator=kw([("podzielność 3", ["przez 3", "trzy", "wielokrotność 3", "wielokrotnosci 3"]),
                                       ("podzielność 5", ["przez 5", "pięć", "piec", "pię", "wielokrotność 5"]),
                                       ("15", ["15", "obydw", "oba", "fizzbuzz"])]),
         expect="FizzBuzz to zadanie: dla liczb podzielnych przez 3 wypisz Fizz, dla podzielnych przez 5 wypisz Buzz, "
                "a dla podzielnych i przez 3, i przez 5 (czyli przez 15) wypisz FizzBuzz. Słowo Fizz zastępuje "
                "liczby podzielne przez 3.")
]


def fill() -> None:
    register(_T)
