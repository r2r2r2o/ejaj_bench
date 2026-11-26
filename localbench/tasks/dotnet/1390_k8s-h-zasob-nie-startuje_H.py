"""k8s-h-zasob-nie-startuje — Kubernetes: nowy zasób wisi w oczekiwaniu bez komunikatu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="k8s-h-zasob-nie-startuje", domain="kubernetes", difficulty=3,
             tags=["edge", "statyczna"],
             title="Kubernetes: nowy zasób wisi w oczekiwaniu bez komunikatu",
             prompt=(
                 "Po wdrożeniu nowej wersji usługi zasób pozostaje w stanie oczekiwania i nie "
                 "startuje, a w dzienniku aplikacji nie ma żadnych wpisów. Wyjaśnij, gdzie "
                 "szukać przyczyny i jakie warunki muszą być spełnione, by zasób ruszył."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["harmonogram", "scheduler", "przydzia", "przydziel", "wolny węzeł", "wolny wezel", "umieszcz"],
                 ["zdarzen", "opis zasobu", "describe", "event", "warunki gotow", "status zasobu"],
                 ["procesor", "cpu", "pamięci", "pamieci", "limit", "żądani", "zadan", "kwot"],
                 ["obraz", "image", "pobran", "rejestr", "tag", "sekret", "montowan", "montowanie"],
             ]),
             solution=(
                 "Pusta dziennik aplikacji oznacza, że proces NIGDY nie wystartował — problem "
                 "jest niżej. Trzeba czytać ZDARZENIA i OPIS zasobu (describe), bo tam widać "
                 "powód. Warunki: (1) HARMONOGRAM musi znaleźć WĘZEŁ z wolnymi zasobami — "
                 "przekroczone ŻĄDANIA procesora lub PAMIĘCI albo LIMIT KWOT trzymają zasób w "
                 "kolejce; (2) OBRAZ musi się pobrać — zły TAG, brak dostępu do REJESTRU albo "
                 "brak SEKRETU rejestru; (3) muszą rozwiązać się zależności zależne od "
                 "środowiska: montowane SEKRETY, konfiguracje, wolumeny. Częsty przypadek: "
                 "zasób czeka na wolumen, który jest przypinany do innej strefy."
             ),
             expect="Brak startu procesu; zdarzenia pokazują brak węzła z zasobami, problem z obrazem lub wolumenem.")
]


def fill() -> None:
    register(_T)
