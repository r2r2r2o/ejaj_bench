# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=anomalie-u-sezon-a-alarm
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""anomalie-u-sezon-a-alarm — Anomalie: alarm przy normalnym szczycie (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='anomalie-u-sezon-a-alarm', domain='anomalie',
             level=6,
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
             solution='Stały próg nie uwzględnia SEZONOWOŚCI: szczyt o tej samej godzinie jest normalny, ale przekracza próg wyznaczony dla średniej doby. Poprawka: porównywać z PROFILEM dla tego samego okresu (ta sama godzina, TEN SAM dzień TYGODNIA), a nie ze średnią globalną. Praktycznie: NORMALIZOWAĆ wartość przez typowy poziom dla danego slotu (ODJĄĆ oczekiwaną wartość albo podzielić przez nią) i dopiero na RESZTACH stosować próg — wtedy odchylenie mierzy to, co nietypowe, a nie to, co duże. Model powinien mieć osobne profile dla dni roboczych i weekendów oraz dla świąt. Zasada: detektor bez sezonowości zamienia normalne szczyty w alarmy, a prawdziwe anomalie gubi w szumie.', expect="""Stały próg nie uwzględnia SEZONOWOŚCI: szczyt o tej samej godzinie jest normalny, ale przekracza próg wyznaczony dla średniej doby. Poprawka: porównywać z PROFILEM dla tego samego okresu (ta sama godzina, TEN SAM dzień TYGODNIA), a nie ze średnią globalną. Praktycznie: NORMALIZOWAĆ wartość przez typowy poziom dla danego slotu (ODJĄĆ oczekiwaną wartość albo podzielić przez nią) i dopiero na RESZTACH stosować próg — wtedy odchylenie mierzy to, co nietypowe, a nie to, co duże. Model powinien mieć osobne profile dla dni roboczych i weekendów oraz dla świąt. Zasada: detektor bez sezonowości zamienia normalne szczyty w alarmy, a prawdziwe anomalie gubi w szumie.""")
]


def fill() -> None:
    register(_T)
