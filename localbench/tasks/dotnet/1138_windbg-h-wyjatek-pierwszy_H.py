"""windbg-h-wyjatek-pierwszy — WinDbg: analiza wskazuje skutek, nie przyczynę

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="windbg-h-wyjatek-pierwszy", domain="windbg", difficulty=3,
             tags=["edge", "statyczna"],
             title="WinDbg: analiza wskazuje skutek, nie przyczynę",
             prompt=(
                 "Zrzut pokazuje miejsce, w którym niepowodzenie zostało już przejęte przez "
                 "warstwę wyżej, choć źródło problemu leżało wcześniej. Wyjaśnij, dlaczego "
                 "debugger staje właśnie tam, a nie u źródła, i jak ustawić przerwanie już na "
                 "samym początku łańcucha zdarzeń."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["drugi", "kolejny", "pierwsz", "ponown", "obsług", "obslug", "przechwyc", "zatrzym"],
                 ["wyjątk", "wyjatek", "dwukrotn", "dwa razy", "zgłoszen"],
                 ["śledzen", "sledzen", "log", "zapis", "kolejnośc"],
                 ["konfiguracj", "przechwytywanie", "pierwszego wyjątku", "ustawien"],
             ]),
             solution=(
                 "Debugger zatrzymuje się na miejscu, gdzie niepowodzenie zostało OBSŁUŻONE albo "
                 "PRZECHWYCONE, a nie tam, gdzie powstało — przy powtórnym zgłoszeniu widzi się "
                 "DRUGI, a nie PIERWSZY wyjątek. To typowy skutek uboczny warstw obsługi, które "
                 "zamieniają jedno niepowodzenie na inne. Dojście do źródła: włączyć zatrzymywanie "
                 "na PIERWSZYM zgłoszeniu (Ustawienia/PRZECHWYTYWANIE pierwszego wyjątku w "
                 "KONFIGURACJI), użyć ŚLEDZENIA i LOGU, które zapisują zdarzenia w KOLEJNOŚCI, i "
                 "przejrzeć zdarzenia poprzedzające w ZAPISIE. Wniosek: miejsce zatrzymania i "
                 "miejsce przyczyny to dwie różne rzeczy; trzeba jawnie poprosić debugger o "
                 "przerwanie na pierwszym zdarzeniu."
             ),
             expect="Debugger staje na obsłużonym/drugim wyjątku; włączyć zatrzymanie na pierwszym zgłoszeniu i przejrzeć log zdarzeń.")
]


def fill() -> None:
    register(_T)
