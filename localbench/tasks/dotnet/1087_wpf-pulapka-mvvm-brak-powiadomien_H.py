"""wpf-pulapka-mvvm-brak-powiadomien — Pułapka WPF: binding nie odświeża się

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="wpf-pulapka-mvvm-brak-powiadomien", domain="wpf", difficulty=3,
             tags=STATIC + ["edge"],
             title="Pułapka WPF: binding nie odświeża się",
             prompt=("WPF nie odświeża widoku po zmianie właściwości. Jaka jest najczęstsza "
                     "przyczyna i jak ją naprawić?"),
             max_tokens=700,
             evaluator=must_have([["inotifypropertychanged", "propertychanged"],
                                  ["powiadom", "notify", "raise", "onpropertychanged", "set"]],
                                 ),
             expect="ViewModel nie implementuje `INotifyPropertyChanged` albo nie podnosi "
                    "`PropertyChanged`. Naprawa: dziedziczenie z `INotifyPropertyChanged` i "
                    "`OnPropertyChanged(nameof(X))` w setterze.")
]


def fill() -> None:
    register(_T)
