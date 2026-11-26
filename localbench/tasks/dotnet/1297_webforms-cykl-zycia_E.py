"""webforms-cykl-zycia — WebForms: cykl życia strony

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-cykl-zycia", domain="webforms", kind="text", difficulty=2,
             tags=["statyczna"],
             title="WebForms: cykl życia strony",
             prompt=("Wymień w kolejności główne etapy cyklu życia strony ASP.NET WebForms "
                     "i powiedz, w którym z nich odczytywane są wartości z formularza."),
             max_tokens=400,
             evaluator=must_have([
                 [["preinit"]],
                 [["init"]],
                 [["load"]],
                 [["postback", "prerender"]],
                 [["preload", "load", "postback event", "event"]],
             ]),
             expect="PreInit → Init → InitComplete → PreLoad → Load → (control events) → "
                    "LoadComplete → PreRender → SaveState → Render → Unload. Wartości z formularza "
                    "są już dostępne w Load i później (wczytane podczas LoadPostData/ProcessPostData "
                    "po Init).",
             solution="Kolejność: PreInit, Init, InitComplete, PreLoad, Load, zdarzenia "
                      "(np. Button.Click), LoadComplete, PreRender, SaveState, Render, Unload. "
                      "Wartości posterunkowe są wczytywane po Init (LoadPostData) i dostępne od Load.")
]


def fill() -> None:
    register(_T)
