"""wpf-binding — WPF: dwukierunkowy binding

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="wpf-binding", domain="wpf", difficulty=2, tags=STATIC,
             title="WPF: dwukierunkowy binding",
             prompt=("Jak w WPF powiązać `TextBox.Text` z właściwością `Nazwa` we ViewModelu "
                     "dwukierunkowo? Pokaż XAML i wymień wymagany interfejs ViewModelu."),
             max_tokens=900,
             evaluator=must_have([["inotifypropertychanged"], ["binding"], ["twoway", "twoway", "mode"]]),
             expect="XAML: `<TextBox Text=\"{Binding Nazwa, Mode=TwoWay, UpdateSourceTrigger=PropertyChanged}\" />`, "
                    "a ViewModel implementuje `INotifyPropertyChanged` (i podnosi PropertyChanged).")
]


def fill() -> None:
    register(_T)
