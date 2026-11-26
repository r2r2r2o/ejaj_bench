"""rozum-pulapka-przestepstwo — Rozumowanie: wskaźniki, które się wykluczają (ekstremalne)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rozum-pulapka-przestepstwo", domain="rozumowanie", difficulty=5,
             title="Rozumowanie: wskaźniki, które się wykluczają (ekstremalne)",
             prompt=("Twierdzenie: „W mieście X 80% przestępstw popełniają osoby bez pracy, więc "
                     "bezrobocie powoduje przestępczość”. Podaj dwa alternatywne wyjaśnienia "
                     "liczby 80% i powiedz, jaka dodatkowa dana jest potrzebna, żeby twierdzenie "
                     "miało sens."),
             max_tokens=650,
             evaluator=must_have([
                 [["wskaznik bazow", "wskaźnik bazow", "base rate", "ile osob bez pracy",
                   "odsetek bezrobotnych", "bezrobotnych jest"]],
                 [["odwrotn", "odwrócon", "kierunek", "przyczynowosc w druga", "przyczynowość w drugą",
                   "to bezrobocie jest skutkiem", "skutkiem przestepstw"]],
                 [["trzecia zmienn", "trzecia zmienną", "confound", "zaklocaj", "zakłócaj",
                   "wyksztalcen", "wykształcen", "ubostw", "ubóstw"]],
             ]),
             expect="Bez wskaźnika bazowego 80% nic nie znaczy: jeśli bez pracy jest 20% populacji, "
                    "to 80% przestępstw to nadreprezentacja; jeśli 90% — to niedoreprezentacja. "
                    "Alternatywy: (1) odwrócona przyczynowość — skazanie utrudnia pracę; "
                    "(2) trzecia zmienna (ubóstwo, wykształcenie) wpływa na oba. Potrzebny odsetek "
                    "bezrobotnych w populacji (wskaźnik bazowy).",
             solution="Liczba 80% bez wskaźnika bazowego (base rate, czyli odsetka bezrobotnych "
                      "w całym mieście) nie mówi "
                      "nic — gdyby bez pracy było 90% mieszkańców, 80% byłoby wręcz "
                      "niedoreprezentacją. Możliwe też odwrócenie kierunku przyczynowości: "
                      "skazanie utrudnia znalezienie pracy, więc to bezrobocie jest skutkiem, "
                      "a nie przyczyną. Trzecia możliwość to wspólna zmienna zakłócająca "
                      "(ubóstwo, wykształcenie) wpływająca na oba zjawiska. Potrzebny udział "
                      "bezrobotnych w populacji ogólnej.")
]


def fill() -> None:
    register(_T)
