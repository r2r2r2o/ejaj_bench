"""wpf-h-tryb-wiazania — WPF: tryb wiązania a źródło (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='wpf-h-tryb-wiazania', domain='wpf', difficulty=3, tags=["edge", "statyczna"],
             title='WPF: tryb wiązania a źródło (H)',
             prompt='Pole tekstowe edytuje właściwość, ale widok nie odświeża się po zmianie z kodu, a UpdateSourceTrigger zmieniono na PropertyChanged. Co jest przyczyną?',
             max_tokens=900,
             evaluator=must_have([
                 ['inotifypropertychanged', 'implementować', 'implementowac', 'podnosić zdarzenie', 'podnosic zdarzenie'],
                 ['tryb', 'twoway', 'w jedną', 'oneway'],
                 ['kierunku kontrolka', 'kierunek od kontrolki', 'nie wpływa na kierunek', 'nie wplywa na kierunek'],
                 ['datacontext', 'źródł', 'zrodl', 'bindowan'],
             ]),
             solution='Zmiana UpdateSourceTrigger reguluje tylko kierunek OD KONTROLKI DO ŹRÓDŁA (kiedy edycja trafia do właściwości) — nie wpływa na kierunek odwrotny. Aby widok odświeżał się po zmianie właściwości z KODU, klasa źródła musi implementować INotifyPropertyChanged i podnosić zdarzenie PropertyChanged, a wiązanie musi mieć tryb co najmniej TwoWay albo OneWay (domyślny dla TextBox to TwoWay). Drugi częsty powód: zmieniono POLA, a nie właściwości, albo wymieniono zagnieżdżoną właściwość CLR źródła bez jej powiadomienia. Bezpośrednie przypisanie FrameworkElement.DataContext jest zmianą dependency property i samo odświeża zależne wiązania. Diagnostyka: w Output okna Visual Studio ustaw „WPF Trace Settings → Data Binding” na Warning. Warto też pamiętać, że INotifyPropertyChanged nie powiadomi o zmianach wewnątrz kolekcji — do tego służy ObservableCollection.',
             expect='UpdateSourceTrigger dotyczy tylko kierunku kontrolka→źródło. Odświeżanie z kodu wymaga INotifyPropertyChanged, właściwości (nie pól) i trybu TwoWay/OneWay.')
]


def fill() -> None:
    register(_T)
