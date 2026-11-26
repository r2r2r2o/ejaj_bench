"""gcp-v-iam-dziedziczenie — GCP: odmowa mimo roli odziedziczonej z organizacji (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='gcp-v-iam-dziedziczenie', domain='gcp',
             difficulty=4,
             tags=['statyczna'],
             title='GCP: odmowa mimo roli odziedziczonej z organizacji (V)',
             prompt='Użytkownik ma rolę w organizacji, a w projekcie i tak dostaje odmowę. Jak działa dziedziczenie uprawnień i co może odebrać dostęp mimo roli?',
             max_tokens=950,
             evaluator=must_have([
                 ['hierarchii', 'organizacja, foldery, projekt'],
                 ['folder', 'projekt, zasób', 'zasob'],
                 ['deny', 'polityki odmowy', 'polityka odmowy', 'warunku przypiętego'],
                 ['pierwszeństwo', 'pierwszenstwo', 'sumują', 'zezwolenia się sumują'],
             ]),
             solution='Uprawnienia w GCP DZIEDZICZĄ się z góry hierarchii: organizacja, foldery, projekt, zasób — i suma obowiązuje w dół. Rola nadana w ORGANIZACJI powinna działać w projekcie, więc odmowa musi pochodzić z dodatkowego mechanizmu: polityki ODMOWY (deny), która ma pierwszeństwo przed zezwoleniami; WARUNKU przypiętego do roli (np. ograniczenie czasu albo źródła); albo braku wymaganego uprawnienia w roli. Węższa rola na niższym poziomie nie usuwa odziedziczonego zezwolenia. Sprawdzenie: przejrzeć skuteczne uprawnienia i polityki odmowy w całej ścieżce od organizacji do zasobu, a nie tylko w projekcie. Zasada: zezwolenia się sumują, ale ODMOWY mają pierwszeństwo, dlatego „mam rolę” nie znaczy „mam dostęp”.',
             expect='Uprawnienia w GCP DZIEDZICZĄ się z góry hierarchii: organizacja, foldery, projekt, zasób — i suma obowiązuje w dół.')
]


def fill() -> None:
    register(_T)
