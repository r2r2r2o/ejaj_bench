"""en-v-much-many — English: much, many, a few, a little (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='en-v-much-many', domain='angielski',
             difficulty=4,
             tags=[],
             title='English: much, many, a few, a little (V)',
             prompt='Fill the gaps: I have ___ time and ___ friends, so I only made ___ calls but spent ___ money. Explain the rule you used.',
             max_tokens=950,
             evaluator=must_have([
                 ['little'],
                 ['few'],
                 ['a few'],
                 ['a little', 'little money'],
             ]),
             solution='I have LITTLE time and FEW friends, so I only made A FEW calls but spent A LITTLE money. Reguła: rzeczowniki NIEPOLICZALNE (time, money, water) łączą się z little / a little, a POLICZALNE w liczbie mnogiej (friends, calls) z few / a few. Różnica między „little/few” a „a little/a few” jest znaczeniowa, nie gramatyczna: bez rodzajnika to „prawie nic” (zabarwienie negatywne), z rodzajnikiem „trochę, ale wystarczająco”. Dlatego LITTLE time i FEW friends brzmi pesymistycznie, a A FEW calls i A LITTLE money to już konkret: kilka telefonów i trochę pieniędzy. Much i many w zdaniach twierdzących brzmią sztucznie — lepiej a lot of.',
             expect='I have LITTLE time and FEW friends, so I only made A FEW calls but spent A LITTLE money.')
]


def fill() -> None:
    register(_T)
