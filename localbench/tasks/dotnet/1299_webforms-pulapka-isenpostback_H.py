"""webforms-pulapka-isenpostback — WebForms: pułapka IsPostBack w Page_Load

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-pulapka-isenpostback", domain="webforms", kind="text", difficulty=3,
             tags=["statyczna", "edge"],
             title="WebForms: pułapka IsPostBack w Page_Load",
             prompt=("Programista wypełnia listę rozwijaną na stronie w każdym odświeżeniu "
                     "strony, bez rozróżnienia pierwszego wejścia od odpowiedzi zwrotnej. Co się "
                     "stanie z wyborem użytkownika i jak to naprawić? Nazwij właściwość strony, "
                     "której należy użyć w warunku."),
             max_tokens=900,
             evaluator=must_have([
                 [["nadpis", "nadpisuj", "reset", "przywrac", "gub", "zeruje", "kasuje"]],
                 [["ispostback", "!ispostback", "if (!isp"]],
                 [["viewstate", "stan", "odtworz", "selectedvalue"]],
             ]),
             expect="Przy każdym postbacku lista jest ponownie wypełniana, więc wybór użytkownika "
                    "zostaje nadpisany/resetowany. Naprawa: wypełniać tylko gdy `!IsPostBack`.",
             solution="Wybór zostanie nadpisany — lista jest odtwarzana przy każdym postbacku i traci "
                      "SelectedValue. Poprawka: `if (!IsPostBack) { /* wypełnij listę */ }`.")
]


def fill() -> None:
    register(_T)
