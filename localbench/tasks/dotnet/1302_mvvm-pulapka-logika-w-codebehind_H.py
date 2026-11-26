"""mvvm-pulapka-logika-w-codebehind — MVVM: pułapka logiki w code-behind

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mvvm-pulapka-logika-w-codebehind", domain="mvvm", kind="text", difficulty=3,
             tags=["statyczna", "edge"],
             title="MVVM: pułapka logiki w code-behind",
             prompt=("Aplikacja WPF opisana jako MVVM ma w pliku widoku procedurę obsługi kliknięcia, "
                     "która zapisuje dane do bazy. Wyjaśnij, dlaczego to łamie wzorzec, jak "
                     "przenieść logikę do warstwy pośredniczącej — nazwij mechanizm wiązania akcji — "
                     "i co zyskujesz w testach jednostkowych."),
             max_tokens=1000,
             evaluator=must_have([
                 [["code-behind", "codebehind", "kodzie za", "za widokiem"]],
                 [["command", "icommand", "relaycommand"]],
                 [["test", "testowaln", "unit test", "jednostkow"]],
                 [["viewmodel", "separacj", "rozdziel", "sprzezenie", "sprzęż"]],
             ]),
             expect="Logika biznesowa w code-behind jest nierozdzielna od widoku: nie da się jej "
                    "przetestować jednostkowo ani użyć w innym widoku. Przenieś ją do metody/komendy "
                    "w ViewModelu (ICommand), a widok niech tylko wywołuje komendę. Zysk: testy "
                    "jednostkowe bez UI i brak sprzężenia z kontrolkami.",
             solution="Code-behind wiąże logikę z UI — nie da się jej przetestować ani użyć ponownie. "
                      "Przenieś zapis do komendy w ViewModelu (ICommand), widok tylko wykonuje "
                      "Command=\"{Binding ZapiszCommand}\". Zyskujesz testy jednostkowe bez okna.")
]


def fill() -> None:
    register(_T)
