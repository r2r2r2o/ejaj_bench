"""wiedza-v-biologia-skala — Wiedza: skala wielkości w biologii (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wiedza-v-biologia-skala", domain="wiedza", difficulty=4, tags=["statyczna"],
             title="Wiedza: skala wielkości w biologii (very hard)",
             prompt=(
                 'Uporządkuj od najmniejszego: komórka bakteryjna, wirus, komórka ludzka, cząsteczka DNA, mitochondrium. Podaj przybliżony rząd wielkości każdego z nich.'
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['nanometr', 'nm'],
                 ['mikrometr', 'µm'],
                 ['wirus', '20', '100 nm'],
                 ['bakteri', '1', '2 µm'],
                 ['dna', '2 nm', 'średnic'],
             ]),
             solution=(
                 "Od najmniejszego: cząsteczka DNA (średnica ok. 2 NANOMETRÓW — to pojedyncza "
                 "helisa), WIRUS (20–300 NM), mitochondrium (ok. 0,5–1 MIKROMETRA), komórka "
                 "BAKTERII (1–2 MIKROMETRY), komórka LUDZKA (10–100 µm). Kluczowa pomyłka: "
                 "wirus jest MNIEJSZY od bakterii, ale większy od cząsteczki DNA."
             ),
             expect="DNA 2 nm < wirus 20–300 nm < mitochondrium < bakteria 1–2 µm < komórka ludzka.")
]


def fill() -> None:
    register(_T)
