"""log-sylogizm-1 — Logika: sylogizm z zasięgiem (poziom trudny)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="log-sylogizm-1", domain="logika", difficulty=3,
             title="Logika: sylogizm z zasięgiem (poziom trudny)",
             prompt=("Wszystkie koty są ssakami. Niektóre ssaki latają. "
                     "Czy wynika z tego, że niektóre koty latają? Odpowiedz TAK/NIE "
                     "i uzasadnij jednym zdaniem, wskazując błąd rozumowania, jeśli istnieje."),
             max_tokens=400,
             evaluator=must_have([
                 # UWAGA: gołe "nie" łapało "Niektóre" z samego promptu — wymagamy
                 # negacji jako osobnego słowa/wniosku, nie fragmentu słowa.
                 ["nie wynika", "nie musi", "nie można wnioskować", "nie jest prawdą",
                  "odpowiedź nie", "to nie wynika", "nieuprawnion"],
                 [["nierozdzielon", "środka", "srodek", "zasięg", "błąd", "blad",
                   "figury", "forma"]],
                 # "ssak" jest w treści — wymagamy NAZWY relacji, nie powtórzenia terminu
                 [["przecina", "część wspóln", "pokrywa", "może nie mieć", "żaden kot",
                   "żaden z kotów", "nie wiadomo, czy", "cross"]],
             ]),
             expect="NIE. Środek („ssaki”) nie jest rozdzielony w żadnej przesłance — "
                    "nie wiemy, czy zbiór latających ssaków przecina się ze zbiorem kotów. "
                    "To błąd nierozdzielonego środka.",
             solution='NIE WYNIKA. Zbiór ssaków, które latają, może nie mieć żadnego wspólnego elementu zbiorem kotów — przesłanki nie mówią, że się PRZECINAją. Środek „ssaki” jest w obu przesłankach NIEROZDZIELONY, więc wniosek jest NIEUPRAWNIONY. Klasyczny błąd nierozdzielonego środka.')
]


def fill() -> None:
    register(_T)
