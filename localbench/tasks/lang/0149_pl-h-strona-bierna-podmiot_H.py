"""pl-h-strona-bierna-podmiot — Polski: podmiot w stronie biernej (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='pl-h-strona-bierna-podmiot', domain='polski', difficulty=3, tags=["edge"],
             title='Polski: podmiot w stronie biernej (H)',
             prompt='W zdaniu „Został wybrany na przewodniczącego” wskaż podmiot i wyjaśnij, kto wykonuje czynność. Dlaczego zdanie nie mówi tego wprost?',
             max_tokens=900,
             evaluator=must_have([
                 ['końcówka', 'końcówki', 'osoba, o której mowa', 'forma domyślna'],
                 ['stron', 'biern'],
                 ['nie mówi', 'nie wskazuje', 'pomija', 'wykonawc'],
                 ['brak', 'nie ma', 'nie podano', 'anonimow'],
             ]),
             solution='Podmiotem jest osoba, o której mowa — w formie DOMYŚLNEJ, bo końcówka „został” wskazuje rodzaj męski, ale samego rzeczownika w zdaniu nie ma. Zdanie jest w STRONIE BIERNEJ: czynność (wybranie) jest przedstawiona z punktu widzenia tego, kogo dotyczy, a WYKONAWCA — czyli kto wybierał (zarząd, walne zgromadzenie) — jest POMINIĘTY. To najważniejsza funkcja strony biernej w tekstach urzędowych: pozwala mówić o skutku bez wskazania odpowiedzialnego. Dlatego w analizie zdań trzeba rozróżnić podmiot (kto został wybrany) od wykonawcy (kto wybierał) — w stronie biernej to NIE TA SAMA osoba, a przy braku dopełnienia wykonawczego („przez kogo”) wykonawcy po prostu BRAK.',
             expect='Podmiot domyślny (on — ten, kogo wybrano); zdanie w stronie biernej pomija WYKONAWCĘ, więc nie wiadomo, kto wybierał.')
]


def fill() -> None:
    register(_T)
