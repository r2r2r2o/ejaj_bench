"""k8s-h-usluga-nie-osiagalna — Kubernetes: usługa istnieje, ale nie kieruje ruchu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="k8s-h-usluga-nie-osiagalna", domain="kubernetes", difficulty=3,
             tags=["edge", "statyczna"],
             title="Kubernetes: usługa istnieje, ale nie kieruje ruchu",
             prompt=(
                 "Zasób usługi sieciowej jest utworzony i ma adres, ale ruch nie dochodzi do "
                 "aplikacji; zasoby aplikacji działają. Wyjaśnij, jak usługa wybiera odbiorców, "
                 "i co sprawdzić, gdy lista jest pusta."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["selektor", "wybór", "wybor", "etykiet", "label", "dopasowan", "zgodn"],
                 ["gotowośc", "gotowosc", "ready", "probe", "sond", "warunk", "przygotowan"],
                 ["port", "portu", "numer", "nazw", "kontener", "cel"],
                 ["selector", "opis", "describe", "endpoint", "punkty końcow", "punkty koncow", "lista"],
             ]),
             solution=(
                 "Usługa nie zna zasobów z nazwy — wybiera je przez SELEKTOR etykiet. Pusta lista "
                 "odbiorców oznacza, że (1) ETYKIETY zasobów nie są ZGODNE z selektorem (literówka "
                 "albo inny zestaw), (2) zasoby nie są GOTOWE, bo sonda gotowości (PROBE) je "
                 "odrzuca — dopóki nie przejdą, nie trafiają do usługi, (3) NUMER PORTU w "
                 "definicji usługi nie odpowiada portowi, na którym słucha KONTENER, albo nazwa "
                 "portu jest inna. Diagnostyka: OPIS usługi i lista PUNKTÓW KOŃCOWYCH — pusta "
                 "lista wskazuje na selektor lub gotowość, niepusta na problem z portem lub "
                 "samą aplikacją."
             ),
             expect="Selektor etykiet, gotowość przez sondę, zgodność portów; sprawdzić opis i punkty końcowe.")
]


def fill() -> None:
    register(_T)
