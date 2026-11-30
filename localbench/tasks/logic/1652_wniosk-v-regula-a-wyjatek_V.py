# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wniosk-v-regula-a-wyjatek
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""wniosk-v-regula-a-wyjatek — Wnioskowanie: reguła i wyjątek w jednym zbiorze (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='wniosk-v-regula-a-wyjatek', domain='wnioskowanie',
             level=5,
             tags=[],
             title='Wnioskowanie: reguła i wyjątek w jednym zbiorze (V)',
             prompt='Zbiór faktów zawiera regułę „jeśli A to B” oraz fakt „A i nie B”. System nie zgłasza błędu, a odpowiedzi są dziwne. Co to znaczy logicznie i jak to wykryć?',
             max_tokens=950,
             evaluator=must_have([
                 ['niespójny', 'niespojny', 'sprzeczny'],
                 ['nie a albo b', 'równoważna', 'rownowazna'],
                 ['z fałszu wynika', 'z falszu wynika', 'wynika wszystko'],
                 ['walidacja konsystencji', 'konsystencji', 'przed wnioskowaniem'],
             ]),
             solution='Reguła „jeśli A to B” jest równoważna zdaniu „nie A albo B”. Zbiór z faktem „A i nie B” wymusza, że A jest prawdziwe i B fałszywe — wtedy reguła jest FAŁSZYWA. Zbiór jest więc NIESPÓJNY (SPRZECZNY) i zgodnie z logiką wynika z niego wszystko, dlatego system „nie zgłasza błędu”, a odpowiedzi są dowolne: z fałszu wynika każde zdanie. To nie błąd wnioskowania, a wadliwa baza wiedzy. Wykrywanie: walidacja KONSYSTENCJI przed wnioskowaniem — sprawdzić, czy żaden fakt nie przeczy REGULE, i zgłosić konflikt zamiast odpowiadać. W systemach produkcyjnych dodaje się priorytety i obsługę wyjątków, ale wyjątek musi być jawny, a nie ukryty w danych.',
             expect="""Reguła „jeśli A to B” jest równoważna zdaniu „nie A albo B”.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: niespójny, niespojny, sprzeczny, z fałszu wynika, z falszu wynika, wynika wszystko, walidacja konsystencji, konsystencji, przed wnioskowaniem.""")
]


def fill() -> None:
    register(_T)
