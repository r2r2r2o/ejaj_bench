"""anomalie-u-sezon-a-alarm — Anomalie: alarm przy normalnym szczycie (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='anomalie-u-sezon-a-alarm', domain='anomalie',
             difficulty=5,
             tags=[],
             title='Anomalie: alarm przy normalnym szczycie (U)',
             prompt='Detektor zgłasza anomalię codziennie o tej samej porze, choć nic się nie dzieje. System ma sezonowość dobową i tygodniową. Jak poprawić detekcję?',
             max_tokens=1100,
             evaluator=must_have([
                 ['profil', 'profilu', 'profil dla'],
                 ['ta sama godzina', 'ten sam dzień', 'slot', 'slotu'],
                 ['reszt', 'reszcie', 'odjąć oczekiwaną', 'odjac oczekiwana'],
                 ['dni robocze', 'weekend', 'świąt', 'swiat'],
             ]),
             solution='Stały próg nie uwzględnia SEZONOWOŚCI: szczyt o tej samej godzinie jest normalny, ale przekracza próg wyznaczony dla średniej doby. Poprawka: porównywać z PROFILEM dla tego samego okresu (ta sama godzina, TEN SAM dzień TYGODNIA), a nie ze średnią globalną. Praktycznie: NORMALIZOWAĆ wartość przez typowy poziom dla danego slotu (ODJĄĆ oczekiwaną wartość albo podzielić przez nią) i dopiero na RESZTACH stosować próg — wtedy odchylenie mierzy to, co nietypowe, a nie to, co duże. Model powinien mieć osobne profile dla dni roboczych i weekendów oraz dla świąt. Zasada: detektor bez sezonowości zamienia normalne szczyty w alarmy, a prawdziwe anomalie gubi w szumie.')
]


def fill() -> None:
    register(_T)
