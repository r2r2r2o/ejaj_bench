"""ml-h-cecha-przyszla — ML: model w produkcji działa gorzej niż w testach

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ml-h-cecha-przyszla", domain="ml", difficulty=3,
             tags=["edge", "statyczna"],
             title="ML: model w produkcji działa gorzej niż w testach",
             prompt=(
                 "Model ma świetne wyniki na zbiorze testowym, a po wdrożeniu traci je z dnia na "
                 "dzień. Wyjaśnij, jaka właściwość danych może to powodować, i jak ją wykryć."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["przyszł", "przyszlos", "późniejsz", "pozniejsz", "po zdarzeniu", "z tej samej chwili", "wyprzedza"],
                 ["dostępn", "dostepn", "w chwili", "czasie rzeczywistym", "produkcj", "nie ma"],
                 ["przeciek", "wyciek", "leak", "informacj", "podgląd", "podglad"],
                 ["czas", "chronolog", "kolejnośc", "kolejnosc", "podział", "podzial", "odcięcie", "odciecie"],
             ]),
             solution=(
                 "Najczęstsza przyczyna to CECHY PRZYSZŁE: w zbiorze historycznym jest kolumna, "
                 "która w chwili predykcji nie jest jeszcze DOSTĘPNA (wynik zdarzenia, status po "
                 "rozstrzygnięciu, dane uzupełnione później). Model uczy się z PRZECIEKU i "
                 "wygląda świetnie, a w produkcji tych danych po prostu nie ma. Wykrycie: (1) "
                 "sprawdzić dla każdej cechy, czy jest DOSTĘPNA w chwili decyzji — pytanie do "
                 "właściciela danych, nie do statystyki; (2) dzielić dane po CZASIE, a nie "
                 "losowo, i mierzyć wyniki na przyszłości; (3) test „czy cecha powstała PO "
                 "etykiecie” — jeśli tak, do usunięcia. Objawem bywa też nagły spadek w "
                 "produkcji, gdy system źródłowy przestaje uzupełniać kolumnę."
             ),
             expect="Cechy przyszłe i przeciek informacji; dzielić po czasie, sprawdzać dostępność cechy w chwili decyzji.")
]


def fill() -> None:
    register(_T)
