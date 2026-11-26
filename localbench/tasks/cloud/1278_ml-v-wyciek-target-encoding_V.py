"""ml-v-wyciek-target-encoding — ML: kodowanie kategorii z wyciekiem celu (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='ml-v-wyciek-target-encoding', domain='ml',
             difficulty=4,
             tags=['statyczna'],
             title='ML: kodowanie kategorii z wyciekiem celu (V)',
             prompt='Model po zakodowaniu zmiennej kategorycznej średnią wartością celu ma świetne wyniki w walidacji i słabe na produkcji. Co przecieka i jak to zrobić poprawnie?',
             max_tokens=950,
             evaluator=must_have([
                 ['kodowanie średnią celu', 'widzi swoją własną wartość'],
                 ['całym zbiorze', 'calym zbiorze', 'razem z wierszem'],
                 ['out-of-fold', 'krzyżowej', 'krzyzowej'],
                 ['wygładzać', 'wygladzac', 'średniej globalnej', 'sredniej globalnej'],
             ]),
             solution='Kodowanie średnią celu jest WYCIEKIEM, gdy liczy się je na CAŁYM zbiorze razem z wierszem, który potem jest oceniany: wiersz „widzi” swoją własną wartość celu, więc model dostaje informację, której nie będzie miał na produkcji. Na produkcji kodowanie liczy się z danych historycznych bez bieżącej obserwacji, stąd spadek. Poprawnie: liczyć kodowanie OUT-OF-FOLD (w KRZYŻOWEJ walidacji, dla każdego folda z pozostałych), a średnią WYGŁADZAĆ ku średniej globalnej, żeby rzadkie kategorie nie były kodowane pojedynczymi obserwacjami. Przy podziale czasowym kodowanie musi używać tylko danych z przeszłości.',
             expect='Kodowanie średnią celu jest WYCIEKIEM, gdy liczy się je na CAŁYM zbiorze razem z wierszem, który potem jest oceniany: wiersz „widzi” swoją własną wartość celu, więc model dostaje informację, której nie będzie miał na produkcji.')
]


def fill() -> None:
    register(_T)
