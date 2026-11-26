"""llm-v-tool-calling — Function calling: kiedy model zawodzi

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="llm-v-tool-calling", domain="llm", difficulty=4,
             title="Function calling: kiedy model zawodzi",
             prompt=(
                 "Asystent ma wybierać między dwoma narzędziami: wyszukiwaniem w bazie wiedzy i "
                 "kalkulatorem. W 30% przypadków wybiera złe narzędzie, choć opisy są poprawne. "
                 "Podaj diagnozę i trzy środki zaradcze, w tym jeden dotyczący samego wyboru narzędzia."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["opis narzędzi", "description", "opis funkcji", "schemat parametr"],
                 ["kilka narzędzi", "za dużo narzędzi", "liczba narzędzi", "zawęzi", "ogranicz"],
                 ["walidacj", "schema", "json schema", "sprawdza argument"],
                 ["fallback", "odmow", "eskalacj", "pytanie do użytkownika", "dopyt"],
                 ["rutowani", "router", "klasyfikator", "dwa etapy", "najpierw wybierz"],
             ]),
             solution=(
                 "Problemem może być słabe rozpoznanie intencji i błędny wybór narzędzia mimo "
                 "poprawnych opisów. Zastosuj zewnętrzny router intencji, dobierz model na podstawie "
                 "ewaluacji wyboru narzędzia na oznaczonym zbiorze i wymuś tool_choice na podstawie "
                 "decyzji routera. Sprawdź macierz pomyłek i zmierz skuteczność zmian."
             ),
             expect="Możliwy błąd rozpoznania intencji; trzy środki, w tym kontrola wyboru narzędzia.")
]


def fill() -> None:
    register(_T)
