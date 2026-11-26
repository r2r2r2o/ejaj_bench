"""vb-v-idisposable-sr — VB.NET: IDisposable, Using i wyjątek w Dispose

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-v-idisposable-sr", domain="vbnet", tags=["statyczna"], difficulty=4,
             title="VB.NET: IDisposable, Using i wyjątek w Dispose",
             prompt=(
                 "Klasa trzyma otwarty strumień i zwalnia go ręcznie, bez pomocy kompilatora. "
                 "Samo zwolnienie kończy się wyjątkiem, a obiekt powstał wewnątrz bloku obsługi "
                 "błędów. Opisz skutki i popraw implementację."
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["using", "użyj bloku using", "instrukcja using"],
                 ["dispose", "zwolnij", "zwalnia"],
                 ["finally", "try finally", "gwarancj"],
                 ["gcfinalize", "finaliz", "destruktor", "suppressfinalize"],
                 ["wyjątek", "rzuca", "przerwan", "wyciek"],
                 ["idempotentn", "wielokrotn", "disposed", "flaga"],
             ]),
             solution=(
                 "Bez `Using` zwolnienie zależy od tego, czy ktoś wywoła `Dispose` — a jeśli "
                 "metoda rzuca WYJĄTEK w środku, sterowanie idzie do `Finally`/`Catch` i zasób "
                 "może nigdy nie zostać zwolniony (WYCIEK). Poprawnie: `Using ... End Using`, "
                 "które gwarantuje wywołanie przez `Finally`. W samej implementacji: trzymać flagę "
                 "`disposed` (metoda ma być IDEMPOTENTNA przy wielokrotnym wywołaniu), nie rzucać "
                 "z `Dispose`, wołać `GC.SuppressFinalize(Me)`, a zwalnianie pól robić w `Finally`."
             ),
             expect="Using = Finally; flaga disposed, brak wyjątków, SuppressFinalize.")
]


def fill() -> None:
    register(_T)
