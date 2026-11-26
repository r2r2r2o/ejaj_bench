"""wnios-falszywa-dychotomia — Wnioskowanie: znajdź błąd w rozumowaniu

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wnios-falszywa-dychotomia", domain="wnioskowanie", difficulty=3,
             title="Wnioskowanie: znajdź błąd w rozumowaniu",
             prompt=("Ktoś argumentuje: „Albo kupujemy nowy serwer, albo projekt padnie. "
                     "Nie kupiliśmy nowego serwera. Więc projekt padnie.” "
                     "Czy wniosek wynika z tych przesłanek? Oceń też, czy pierwsza przesłanka "
                     "jest uzasadniona i jakie możliwości mogłaby pomijać."),
             max_tokens=400,
             evaluator=must_have([
                 [["falszyw", "fałszyw", "dychotomi", "alternatyw"]],
                 [["załozen", "założen", "przesłank", "przeslank"]],
                 [["inne", "trzecia opcja", "więcej niż dwie"]],
                 [["wynika logicznie", "logicznie wynika", "wynika z przesłanek", "sylogizm alternatywn", "poprawny schemat"]],
             ]),
             expect="Z P lub Q i nie P logicznie wynika Q. Fałszywa dychotomia może dotyczyć nieuzasadnionej pierwszej przesłanki, nie poprawności schematu.",
             solution="Wniosek logicznie wynika z przesłanek: P lub Q oraz nie P daje Q (sylogizm alternatywny). Jednak pierwsza przesłanka może być fałszywa: pomija inne opcje, np. optymalizację lub chmurę. To możliwa fałszywa dychotomia w przesłance, a nie błąd formy wnioskowania.")
]


def fill() -> None:
    register(_T)
