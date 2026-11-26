"""webforms-v-viewstate-ukryty — WebForms: dane giną mimo `ViewState` (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='webforms-v-viewstate-ukryty', domain='webforms',
             difficulty=4,
             tags=['statyczna'],
             title='WebForms: dane giną mimo `ViewState` (V)',
             prompt='Kontrolka trzyma listę wyborów w `ViewState`, ale po ogłoszeniu zmiany przez zdarzenie wyboru lista jest pusta. Co dzieje się z `ViewState` i jak temu zapobiec?',
             max_tokens=950,
             evaluator=must_have([
                 ['viewstate'],
                 ['postback', 'odświeżeni', 'odswiezeni', 'przesłani'],
                 ['inicjalizacj', 'init', 'load', 'wypełnij ponownie', 'wypelnij ponownie'],
                 ['page_load', 'odtworz', 'odbuduj', 'nie jest odtwarzany', 'nie jest odtwarzana'],
             ]),
             solution='W WebForms VIEWSTATE jest odtwarzany w określonej kolejności cyklu życia strony: po INICJALIZACJI, a przed zdarzeniami. Jeśli dane są wypełniane dopiero w Page_Load po POSTBACKU i nadpisują to, co przyszło, albo kontrolka jest tworzona dynamicznie ZA PÓŹNO, to lista zostaje pusta. Przy dynamicznych kontrolkach trzeba je ODTWORZYĆ (odbudować) przy każdym żądaniu w tym samym miejscu cyklu, w którym powstały. Dodatkowe powody: wyłączony ViewState dla kontrolki, za duży rozmiar ukrytego pola (obcinany), albo zebranie danych z ViewState przed jego odtworzeniem. Zasada: budować kontrolki w Init, a dane uzupełniać potem — nigdy odwrotnie.',
             expect='W WebForms VIEWSTATE jest odtwarzany w określonej kolejności cyklu życia strony: po INICJALIZACJI, a przed zdarzeniami.')
]


def fill() -> None:
    register(_T)
