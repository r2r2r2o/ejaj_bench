"""ml-h-rozklad-trening-test — ML: przeciek przez normalizację (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='ml-h-rozklad-trening-test', domain='ml', difficulty=3, tags=["edge", "statyczna"],
             title='ML: przeciek przez normalizację (H)',
             prompt='Standaryzacja wykonana na CAŁYM zbiorze przed podziałem na trening i test daje na teście wyniki lepsze niż w produkcji. Jaki to błąd?',
             max_tokens=900,
             evaluator=must_have([
                 ['data leakage', 'przeciek informacji', 'wyciek informacji'],
                 ['zawierają informację z', 'zawieraja informacje z', 'zawyżony', 'zawyzony'],
                 ['na treningu', 'tylko na treningu', 'fit na treningu', 'treningow'],
                 ['statystyk', 'sredni', 'średni', 'odchylen'],
             ]),
             solution='To PRZECIEK INFORMACJI (data leakage): statystyki (średnia, odchylenie standardowe) policzone na CAŁYM ZBIORZE zawierają informację z części testowej, więc model „widział” coś, czego w produkcji nie zobaczy. Skutek: wynik na teście jest zawyżony, a na produkcji spada. Poprawnie: podziel dane NAJPIERW, a potem FIT transformacji TYLKO NA TRENINGU i tym samym obiektem przekształć test (w scikit-learn: Pipeline + fit_transform na treningu, transform na teście; walidacja krzyżowa wewnątrz treningu). Ta sama zasada dotyczy imputacji braków, selekcji cech, kodowania kategorii i ważenia klas. Reguła do zapamiętania: wszystko, co liczy STATYSTYKI z danych, jest częścią modelu i musi być dopasowane wyłącznie na treningu.',
             expect='Przeciek: statystyki policzone na całym zbiorze przed podziałem. Transformacje dopasowuje się WYŁĄCZNIE na treningu, potem stosuje na teście (Pipeline).')
]


def fill() -> None:
    register(_T)
