"""aws-h-budzet-vs-blokada — AWS: budżet (budget) a blokada konta (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="aws-h-budzet-vs-blokada", domain="aws", difficulty=3, tags=["edge", "statyczna"],
             title="AWS: budżet (budget) a blokada konta (hard)",
             prompt=(
                 "Wdrożyłeś alert budżetowy na 100 USD i przy 120 USD nic się nie stało — nikt "
                 "nie dostał nawet maila. Wyjaśnij, jak działa AWS Budgets i czego się po nim "
                 "spodziewać."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["budżet nie zatrzymuje", "nie zatrzymuje zasobów", "budżet tylko alarmuje",
                  "sam nie blokuje", "nie wyłącza"],
                 ["sns", "powiadomien", "e-mail", "maila", "subskrypcj"],
                 ["opóźnien", "opoznien", "do 24 godzin", "raz na dobę", "nie w czasie rzeczywistym",
                  "co kilka godzin"],
                 ["budget action", "budget actions", "akcj", "zatrzymanie instancji", "action"],
             ]),
             solution=(
                 "AWS Budgets sam nie zatrzymuje zasobów — budżet tylko alarmuje, i to dopiero po "
                 "wysłaniu powiadomienia przez SNS (trzeba mieć subskrypcję, inaczej mail nie "
                 "przyjdzie). Dane o kosztach są opóźnione o dobę, więc alert nie jest w czasie "
                 "rzeczywistym. Realną blokadę dają dopiero Budget Actions (akcja na próg), ale i "
                 "one działają z opóźnieniem."
             ),
             expect="Budgets alarmuje przez SNS, dane dobowe; blokuje dopiero Budget Action.")
]


def fill() -> None:
    register(_T)
