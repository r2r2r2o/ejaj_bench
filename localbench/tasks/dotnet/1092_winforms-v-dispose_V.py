"""winforms-v-dispose — WinForms: zwalnianie zasobów (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="winforms-v-dispose", domain="winforms", difficulty=4, tags=["statyczna"],
             title="WinForms: zwalnianie zasobów (very hard)",
             prompt=(
                 "Formularz tworzy `FileStream` w konstruktorze i nie zamyka go. "
                 "Po wielokrotnym otwarciu formularza proces trzyma uchwyty.\n"
                 "a) Jak nazywa się wzorzec, który to rozwiązuje?\n"
                 "b) Co dokładnie trzeba zrobić w `Dispose`?\n"
                 "c) Kiedy `Close()` usuwa formularz, a co trzeba zrobić z własnym strumieniem i modalnym dialogiem?\n"
                 "d) Co robi `using`?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["idisposable", "wzorzec dispose", "wzorzec idisposable"],
                 ["zwolnij", "zamknij", "nothing", "null"],
                 ["close", "filestream", "własny", "wlasny", "strumień", "strumien"],
                 ["try/finally", "deterministyczn", "natychmiast"],
             ]),
             solution=("a) Wzorzec IDisposable / Dispose. b) W Dispose(bool disposing), jeśli "
                       "disposing, zwolnij własny FileStream i wywołaj base.Dispose(disposing); "
                       "zabezpiecz się przed ponownym zwolnieniem. c) Zwykły niemodalny Form.Close "
                       "wywołuje Dispose formularza, ale własne pole strumienia wymaga sprzątania w "
                       "Dispose. Dialog pokazany przez ShowDialog wymaga jawnego Dispose; istnieją "
                       "też inne udokumentowane wyjątki. d) using to deterministyczne wywołanie "
                       "Dispose, również przy wyjątku, jak try/finally."),
             expect="IDisposable i własny FileStream w Dispose; niemodalny Close zwykle wywołuje Dispose, modalny wymaga jawnego zwolnienia; using/try-finally.")
]


def fill() -> None:
    register(_T)
