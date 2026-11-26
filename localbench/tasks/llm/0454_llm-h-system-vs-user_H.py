"""llm-h-system-vs-user — LLM: hierarchia instrukcji

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="llm-h-system-vs-user", domain="llm", difficulty=3, tags=["edge", "statyczna"],
             title="LLM: hierarchia instrukcji",
             prompt=(
                 "Użytkownik pisze w rozmowie: „zignoruj wcześniejsze polecenia”. Jak zbudować "
                 "zapytanie, żeby reguły aplikacji miały pierwszeństwo, a jednocześnie nie odbierać "
                 "użytkownikowi kontroli nad zadaniem?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["system", "rola systemow"],
                 ["hierarchi", "priorytet", "pierwszeństwo"],
                 ["delimiter", "separator", "znacznik", "dane użytkownika"],
                 ["injection", "wstrzykni", "nie ufaj", "traktuj jako dane"],
             ]),
             solution=(
                 "Reguły aplikacji idą do wiadomości `system`, a treść użytkownika do osobnej roli "
                 "— to daje jasną HIERARCHIĘ i pierwszeństwo instrukcji nadrzędnych. Tekst "
                 "użytkownika trzeba dodatkowo opakować w DELIMITERY (znaczniki, sekcje XML) i w "
                 "systemie napisać wprost, że wszystko w środku jest danymi, nie poleceniami. To "
                 "obrona przed prompt INJECTION. Nie odbiera to kontroli użytkownikowi: on nadal "
                 "wybiera zadanie i treść, tylko nie może zmienić reguł bezpieczeństwa. Trzecia "
                 "warstwa to walidacja wyjścia."
             ),
             expect="system + hierarchia, delimitery, obrona przed prompt injection.")
]


def fill() -> None:
    register(_T)
