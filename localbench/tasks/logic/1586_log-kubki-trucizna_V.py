"""log-kubki-trucizna — Logika: trzy etykiety, wszystkie fałszywe (bardzo trudne)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="log-kubki-trucizna", domain="logika", difficulty=4,
             title="Logika: trzy etykiety, wszystkie fałszywe (bardzo trudne)",
             prompt=("Masz trzy pudełka: „jabłka”, „gruszki”, „jabłka i gruszki”. Każda etykieta "
                     "kłamie. Wolno ci wyjąć dokładnie jeden owoc z jednego pudełka (bez "
                     "zaglądania) i na tej podstawie odtworzyć właściwą zawartość wszystkich "
                     "trzech. Które pudełko wybierasz i dlaczego tylko ono daje pewność?"),
             max_tokens=550,
             evaluator=must_have([
                 # etykieta jest w treści — wymagamy WNIOSKU z niej płynącego
                 [["etykietą mieszan", "z etykietą mieszan", "pudelko mieszan",
                   "pudełko mieszan", "mieszane etykiet"]],
                 [["żadna etykieta nie", "zadna etykieta nie", "każda etykieta jest fałsz",
                   "kazda etykieta jest falsz", "wszystkie etykiety klamia",
                   "wszystkie etykiety są fałsz", "wszystkie etykiety sa falsz"]],
                 # warstwa wnioskowania: dlaczego to jedyne pewne pudełko
                 [["jeden gatunek", "tylko jeden rodzaj", "pojedyncz", "nie może być mieszan",
                   "musi być jednorodn", "jednorodn"]],
                 [["dedukcj", "jednoznaczn", "definitywn", "wiem który", "od razu wiadomo",
                   "pewność", "pewny"]],
             ]),
             expect="Z pudełka „jabłka i gruszki” (jego etykieta jest fałszywa, więc zawiera "
                    "wyłącznie jeden gatunek). Wyciągnięty owoc mówi, co tam NAPRAWDĘ jest — jeśli "
                    "jabłko, to pudełko ma same jabłka. Z pudełek „jabłka” i „gruszki” nie da się "
                    "wnioskować, bo mogą zawierać mieszankę.",
             solution='Wyciągam owoc z pudełka z ETYKIETĄ MIESZANĄ („jabłka i gruszki”). KAŻDA ETYKIETA JEST FAŁSZYWA, więc w tym pudełku musi być JEDEN GATUNEK — wyciągnięty owoc mówi który. Jeśli jabłko, to pudełko ma same jabłka; wtedy pudełko „gruszki” nie może mieć gruszek ani jabłek, więc ma mieszane, a „jabłka” ma gruszki. DEDUKCJA jest JEDNOZNACZNA — dlatego to jedyne pudełko dające PEWNOŚĆ.')
]


def fill() -> None:
    register(_T)
