"""yaml-h-wielolinijkowy-tekst — YAML: `|` a `>` (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-h-wielolinijkowy-tekst", domain="yaml", difficulty=3, tags=["edge", "statyczna"],
             title="YAML: `|` a `>` (hard)",
             prompt=(
                 "W konfiguracji jest blok tekstu opisowego i skrypt wielolinijkowy. Czym różni się "
                 "zapis z pionową kreską od zapisu ze znakiem `>` i który wybrać gdzie?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['nowe linie', 'nowych linii', 'zachowuje podział', 'każda linia osobno', 'zachowuje znaki końca wiersza'],
                 ['złożenie', 'zlozenie', 'skleja spacjami', 'zamienia na spacje', 'jedną linię', 'zastępuje pojedyncze przejścia', 'zastepuje pojedyncze przejscia'],
                 ['skryptów i poleceń', 'skryptow i polecen', 'polecenia do wykonania', 'uruchomienie', 'shebang', 'skrypt powłoki', 'skrypt powloki'],
                 ['akapit', 'akapicie', 'proza', 'prozy', 'ciągły tekst', 'ciagly tekst'],
             ]),
             solution=(
                 "Pionowa kreska (`|`) zachowuje NOWE LINIE — każda linia zostaje osobną linią, "
                 "więc nadaje się do SKRYPTÓW i poleceń. Nawias kątowy (`>`) ZŁOŻENIE (folded): "
                 "pojedyncze nowe linie zamienia na SPACJE, więc daje ciągły akapit — dobry do "
                 "OPISÓW/prozy. Dodatkowo `|-` ucina końcowy znak nowej linii, a `>+` go zachowuje."
             ),
             expect="| zachowuje nowe linie (skrypty), > skleja spacjami (akapity).")
]


def fill() -> None:
    register(_T)
