"""terraform-h-licznik-na-mapie — Terraform: licznik zamiast mapy (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='terraform-h-licznik-na-mapie', domain='terraform', difficulty=3, tags=["edge"],
             title='Terraform: licznik zamiast mapy (H)',
             prompt='Zasoby utworzone przez for_each podmieniono w kodzie na count, bo „było prościej”. Jaki to miało skutek przy zmianie jednego elementu i jak wrócić bezpiecznie?',
             max_tokens=900,
             # F0400: zachowane adresy dostają nowe atrybuty, ostatni slot znika;
             # wymiana wynika z ForceNew, nie z 'przesuwania się elementów'.
             evaluator=must_have([
                 ['usuwa', 'usunięcie', 'usuniecie', 'odtwarza', 'stracisz', 'traci'],
                 ['adres', 'indeks', 'numer'],
                 ['przesuwają się', 'przesuwaja sie', 'wszystkie kolejne', 'ogranicza',
                  'nowe atrybuty', 'dostają nowe', 'dostaja nowe', 'zachowane adresy',
                  'slot znika', 'ostatni slot'],
                 ['state mv', 'terraform state mv', 'import'],
                 ['ForceNew', 'wymusza wymianę', 'wymusza wymiane', 'zależy od atrybutu',
                  'zalezy od atrybutu', 'zależnie od atrybutu', 'zaleznie od atrybutu',
                  'aktualizacja w miejscu'],
             ]),
             solution='Skutek: count adresuje zasoby po INDEKSIE NUMEROWANYM (element[0], element[1]…), więc po usunięciu elementu ze środka listy zachowane adresy DOSTAJĄ NOWE ATRYBUTY (wartości kolejnego elementu), a ostatni slot znika — skoro zmienione atrybuty wymuszają WYMIANĘ (ForceNew), Terraform planuje USUNIĘCIE i ponowne utworzenie zasobów, które nie powinny się zmienić (a przy bazach danych to utrata danych). for_each adresuje zasoby KLUCZEM (element["k1"]), więc usunięcie jednego klucza dotyczy tylko tego zasobu. Powrót zrobisz BEZPIECZNIE przez terraform state mv (przemapowanie adresów pojedynczo) albo terraform import — nie przez samo przepisanie kodu. Wniosek: count do jednorodnych kopii; wszystko, co ma tożsamość, powinno używać for_each z mapy.',
             expect='Zachowane adresy dostają nowe atrybuty (wymiana, bo ForceNew), ostatni slot znika. Wróć przez for_each + terraform state mv.')
]


def fill() -> None:
    register(_T)
