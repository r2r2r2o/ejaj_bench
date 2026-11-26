"""k8s-h-aktualizacja-przerwala — Kubernetes: wdrożenie nowej wersji zatrzymało się w połowie

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="k8s-h-aktualizacja-przerwala", domain="kubernetes", difficulty=3,
             tags=["edge", "statyczna"],
             title="Kubernetes: wdrożenie nowej wersji zatrzymało się w połowie",
             prompt=(
                 "Aktualizacja zatrzymała się, część zasobów działa w starej wersji, część w "
                 "nowej, a kolejne próby nie ruszają. Wyjaśnij, dlaczego aktualizacja stoi, i "
                 "jak bezpiecznie wrócić do działającej wersji."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["gotow", "gotowosc", "ready", "probe", "sond", "nie przechodz", "nie wstaje"],
                 ["strategi", "rolling", "krocząc", "kroczac", "maksymaln", "partia", "fala"],
                 ["wycofan", "rollback", "poprzedni", "wstecz", "rewizj", "historia"],
                 ["przyczyn", "opis", "log", "zdarzen", "nie usuwaj", "zachowaj", "diagnoz"],
             ]),
             solution=("RollingUpdate czeka na gotowość nowych Podów; błędna sonda lub problem "
                       "uruchomienia może zatrzymać aktualizację. Zbierz opis, zdarzenia i logi, "
                       "sprawdź historię i wycofaj do poprzedniej rewizji. Przy jednej replice "
                       "maxUnavailable: 0 i maxSurge: 1 mogą utrzymać stary zdrowy Pod, aż nowy "
                       "będzie gotowy, jeśli są zasoby i aplikacja na to pozwala. To nie gwarantuje "
                       "dostępności, gdy jedyny stary Pod już nie działa."),
             expect="Sprawdzić gotowość, przyczynę i historię, wykonać rollback; strategia surge i stan starego Poda warunkują dostępność.")
]


def fill() -> None:
    register(_T)
