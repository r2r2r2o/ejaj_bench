"""llm-bezpieczenstwo — LLM: prompt injection

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-bezpieczenstwo", domain="llm", difficulty=2, lang="pl", title="LLM: prompt injection",
         prompt=("Zdefiniuj prompt injection (1 zdanie) i podaj 3 zabezpieczenia aplikacji, która wstawia treści "
                 "z internetu do promptu. Jedno konkretne rozwiązanie na linię."),
         max_tokens=450,
         evaluator=kw([("definicja", ["instrukcj", "wtre", "w treści", "w tresci", "nadpisa", "omija", "użytkownik", "uzytkownik"]),
                       ("osobne konteksty", ["oznacz", "delimiter", "separator", "<data>", "tag", "rol"]),
                       ("walidacja wyjścia", ["walidac", "sprawdz", "filter", "allowlist", "schema"]),
                       ("minimalne uprawnienia", ["uprawnien", "least privilege", "zakres", "izolac", "sandbox"])]),
         expect="Prompt injection: treść (np. ze strony) zawiera instrukcje, które próbują nadpisać instrukcje "
                "systemowe i zmusić model do innego działania. Zabezpieczenia: wyraźne wydzielenie treści "
                "nabywanej (delimitery/role), walidacja i filtrowanie wyjścia, minimalne uprawnienia narzędzi "
                "(model nie wykonuje dowolnego kodu).")
]


def fill() -> None:
    register(_T)
