"""olap-v-slicing-dicing — OLAP: slice vs dice (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="olap-v-slicing-dicing", domain="olap", difficulty=4, tags=["statyczna"],
             title="OLAP: slice vs dice (very hard)",
             prompt=(
                 "Czym różni się slice od dice w OLAP? Podaj przykład i wyjaśnij, jak to się "
                 "przekłada na SQL."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["slice", "kroj", "plastr"],
                 ["jeden wymiar", "jednej wartości", "jedna wartość", "jedna wartosc", "jednym wymiarze"],
                 ["dice", "podkostk", "podkostkę", "podkostke"],
                 ["kilka wymiar", "wielu wymiar", "kilku wymiar", "wielu wymiarach", "kilka wymiarów"],
                 ["where", "warunek", "filtr na"],
             ]),
             solution=(
                 "SLICE to „plaster”: filtrujemy po JEDNYM wymiarze (np. tylko rok 2026), reszta "
                 "zostaje. DICE to „podkostka”: zawężamy KILKA wymiarów naraz (rok 2026, region "
                 "EMEA, kategoria A). W SQL oba to warunki WHERE — slice to jeden predykat, dice "
                 "to kilka predykatów na różnych wymiarach."
             ),
             expect="Slice = jeden wymiar, dice = kilka wymiarów; w SQL oba przez WHERE.")
]


def fill() -> None:
    register(_T)
