"""wpf-v-inotifypropertychanged — WPF: widok nie reaguje na zmianę właściwości (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='wpf-v-inotifypropertychanged', domain='wpf',
             difficulty=4,
             tags=['statyczna'],
             title='WPF: widok nie reaguje na zmianę właściwości (V)',
             prompt='Pole zmienia się w kodzie, ale kontrolka na ekranie nie. Nie ma błędu wiązania. Co trzeba dodać, by widok się odświeżył?',
             max_tokens=950,
             evaluator=must_have([
                 ['inotifypropertychanged', 'propertychanged'],
                 ['nazw', 'kwargs', 'caller member', 'callermember'],
                 ['binding', 'właściwośc', 'wlasciwosc', 'właściwości', 'wlasciwosci'],
                 ['wywołać zdarzenie', 'wywolac zdarzenie', 'propertychanged z nazwą', 'setterze', 'seterze'],
             ]),
             solution='Wiązanie działa jednokierunkowo od modelu do widoku tylko wtedy, gdy model POWIADAMIA o zmianie. Trzeba zaimplementować INOTIFYPROPERTYCHANGED i w seterze każdej WŁAŚCIWOŚCI wywołać zdarzenie PropertyChanged z NAZWĄ tej właściwości. Nazwa musi się zgadzać — literówka w niepustej nazwie może sprawić, że widok nie odświeży się; null lub pusty ciąg oznacza zmianę wszystkich właściwości, choć wartość się zmieniła i żadnego błędu nie widać. Warto używać atrybutu CallerMemberName, żeby nazwę generował kompilator. Drugi powód milczenia: modyfikacja pola z pominięciem setera — wtedy zdarzenie nie jest wywoływane. Uwaga na kolekcje: dla listy potrzebne jest ObservableCollection, nie zwykła lista.',
             expect='Wiązanie działa jednokierunkowo od modelu do widoku tylko wtedy, gdy model POWIADAMIA o zmianie.')
]


def fill() -> None:
    register(_T)
