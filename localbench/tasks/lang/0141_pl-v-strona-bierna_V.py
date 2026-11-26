"""pl-v-strona-bierna — Polski: strona bierna i jej ograniczenia (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pl-v-strona-bierna", domain="polski", difficulty=4, tags=["statyczna"],
             title="Polski: strona bierna i jej ograniczenia (very hard)",
             prompt=(
                 'Dlaczego czasownik „zostać” jest wygodny w stronie biernej, a „być” bywa mylący? Podaj przykłady i regułę wyboru.'
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['zostać', 'zostac'],
                 ['być', 'byc'],
                 ['dokonan', 'czynność', 'czynnosc'],
                 ['stan', 'rezultat', 'wynik'],
                 ['imiesłów', 'imieslow'],
             ]),
             solution=(
                 "„Zostać” + IMIESŁÓW bierny podkreśla CZYNNOŚĆ i jej sprawcę: „Raport został "
                 "napisany przez Annę”. „Być” + imiesłów opisuje raczej STAN/REZULTAT: „Raport "
                 "jest napisany” — interesuje nas skutek, nie kto i kiedy. Reguła: `zostać` do "
                 "zdarzeń (dokonanych) i gdy ważny jest sprawca, `być` do opisu stanu. Przy "
                 "czasownikach NIEDOKONANYCH `zostać` brzmi źle — wtedy strona bierna z `być` "
                 "jest naturalna."
             ),
             expect="Zostać = czynność/dokonane, być = stan/wynik; imiesłów bierny.")
]


def fill() -> None:
    register(_T)
