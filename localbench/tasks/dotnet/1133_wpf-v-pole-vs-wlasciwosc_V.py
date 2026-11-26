"""wpf-v-pole-vs-wlasciwosc — WPF: zmiana pola w modelu nie odświeża widoku

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wpf-v-pole-vs-wlasciwosc", domain="wpf", difficulty=4,
             tags=["statyczna"],
             title="WPF: zmiana pola w modelu nie odświeża widoku",
             prompt=(
                 "W modelu widoku jedno powiązanie działa, a drugie nie, choć w kodzie wyglądają "
                 "tak samo. Wyjaśnij, od czego zależy, czy zmiana dociera do ekranu, i jak "
                 "zaprojektować model, żeby nie było wątpliwości."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["pole", "właściwośc", "wlasciwosc", "akcesor", "setter"],
                 ["powiadomie", "notyfikacj", "zawiadamian", "event"],
                 ["nazw", "tekstow", "magiczn", "napis", "literow"],
                 ["wiązan", "zwiazan", "binding", "ścieżk", "sciez"],
             ]),
             solution=(
                 "Widok wiąże się z WŁAŚCIWOŚCIĄ, nie z polem: powiązanie musi mieć ŚCIEŻKĘ do "
                 "publicznego AKCESORA (GET/SET). Zmiana POLA nie jest widoczna, dopóki nie "
                 "zostanie zgłoszone POWIADOMIENIE o zmianie — a zgłasza się je dla WŁAŚCIWOŚCI. "
                 "Drugi warunek to zgodność NAZWY w powiadomieniu: jeśli nazwa jest podana jako "
                 "TEKST i się rozjedzie z rzeczywistą nazwą, powiadomienie trafia w próżnię. "
                 "Dlatego różnica „oba wyglądają tak samo” polega zwykle na tym, że jeden "
                 "przechodzi przez właściwość z powiadomieniem, a drugi nie. Projekt: tylko "
                 "właściwości publiczne, powiadomienia z nazwą wyprowadzaną z kodu (nie "
                 "literalnie powtarzaną), zero logiki w setterach poza zgłoszeniem, a stan "
                 "wyliczany z jednego źródła."
             ),
             expect="Wiązanie dotyczy właściwości z akcesorami; bez powiadomienia o zmianie i zgodnej nazwy widok się nie odświeży.")
]


def fill() -> None:
    register(_T)
