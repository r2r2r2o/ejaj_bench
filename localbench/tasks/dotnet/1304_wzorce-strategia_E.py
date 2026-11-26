"""wzorce-strategia — Wzorzec Strategy: kiedy zamiast łańcucha if-ów

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wzorce-strategia", domain="wzorce", kind="text", difficulty=2,
             tags=["statyczna"],
             title="Wzorzec Strategy: kiedy zamiast łańcucha if-ów",
             prompt=("Opisz wzorzec Strategy. Kiedy warto go użyć zamiast `if/else` lub `switch`? "
                     "Podaj przykład z kodu, który zastępujesz."),
             max_tokens=900,
             evaluator=must_have([
                 [["interfejs", "interface", "abstrakcj"]],
                 [["kontekst", "context", "klient"]],
                 [["if", "switch", "warunk"]],
                 [["wymienialn", "zamienn", "podmien", "wariant", "algorytm"]],
             ]),
             expect="Strategy wyciąga rodzinę algorytmów do wspólnego interfejsu, a kontekst "
                    "deleguje wywołanie do aktualnie wstrzykniętego wariantu. Zamiast rosnącego "
                    "`switch` po typie dodajesz nową klasę implementującą interfejs — bez zmiany "
                    "kodu, który jej używa (Open/Closed).",
             solution="Interfejs ze wspólną operacją, kilka klas z wariantami algorytmu, kontekst "
                      "trzymający referencję. Zamiast switch/if po typie wybierasz obiekt — dodanie "
                      "wariantu to nowa klasa, bez ruszania kontekstu (OSP).")
]


def fill() -> None:
    register(_T)
