"""ps-u-blad-a-terminacja — PowerShell: polecenie nie zatrzymuje skryptu (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='ps-u-blad-a-terminacja', domain='powershell',
             difficulty=5,
             tags=['statyczna'],
             title='PowerShell: polecenie nie zatrzymuje skryptu (U)',
             prompt='Skrypt ma kończyć się na błędzie, ale mimo błędu leci dalej. Co decyduje o tym, czy błąd jest kończący, i jak wymusić zatrzymanie?',
             max_tokens=1100,
             evaluator=must_have([
                 ['erroraction', 'erroractionpreference', 'silentlycontinue', 'stop'],
                 ['kończąc', 'konczac', 'terminat', 'nie kończ', 'nie koncz'],
                 ['try', 'catch', 'throw'],
                 ['kod', 'exit', 'wynik'],
             ]),
             solution='PowerShell rozróżnia błędy kończące i niekończące. Dla błędów PowerShell ustaw -ErrorAction Stop lub $ErrorActionPreference = "Stop"; try/catch pozwala je obsłużyć, a throw ponownie zgłosić. Nieobsłużony błąd kończący skrypt w nowym procesie pwsh -File lub -Command normalnie daje kod wyjścia 1. Jeśli błąd złapano lub ukryto, należy samemu określić kod exit i propagację. Programy natywne mają własne kody ($LASTEXITCODE), które trzeba osobno sprawdzać; lokalny parametr może nadpisać preferencję.')
]


def fill() -> None:
    register(_T)
