# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wzorce-u-obserwator-a-wyciek
# verifier_kind=rubric_judge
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
"""wzorce-u-obserwator-a-wyciek — Wzorce: obserwatorzy nie są usuwani (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='wzorce-u-obserwator-a-wyciek', domain='wzorce',
             level=6,
             tags=[],
             title='Wzorce: obserwatorzy nie są usuwani (U)',
             prompt='Aplikacja działa coraz wolniej po każdej aktualizacji widoku, a obiekty nie znikają z pamięci. Wzorzec obserwatora jest używany poprawnie. Co jest niedopatrzeniem?',
             max_tokens=1100,
             evaluator=must_have([
                 ['lista rośnie', 'lista rosnie', 'referencje do obserwatorów'],
                 ['odsubskrybować', 'odsubskrybowani', 'odpięcie', 'odpiecie'],
                 ['dłużej', 'dluzer', 'żyje dłużej', 'zyje dluzej'],
                 ['cyklu życia', 'cyklu zycia', 'słabych referencji', 'slabych referencji'],
             ]),
             solution='Podmiot trzyma referencje do OBSERWATORÓW i powiadamia ich przy każdej zmianie. Jeśli obserwatorzy nie są USUWANI (odsubskrybowani), lista rośnie, a obiekty pozostają w pamięci, bo podmiot żyje dłużej — to WYCIEK pamięci. Efekt uboczny: każda aktualizacja odwiedza coraz więcej nieaktualnych odbiorców, stąd spadek wydajności. Poprawka: obserwator powinien odsubskrybować się przy końcu swojego CYKLU ŻYCIA (i to jest część kontraktu, nie uprzejmość), a podmiot powinien używać słabych referencji tam, gdzie to możliwe. Zasada: każde zasubskrybowanie musi mieć odpowiadające odpięcie — inaczej długo żyjący podmiot trzyma wszystkich, którzy kiedykolwiek się zapisali.', expect="""Podmiot trzyma referencje do OBSERWATORÓW i powiadamia ich przy każdej zmianie. Jeśli obserwatorzy nie są USUWANI (odsubskrybowani), lista rośnie, a obiekty pozostają w pamięci, bo podmiot żyje dłużej — to WYCIEK pamięci. Efekt uboczny: każda aktualizacja odwiedza coraz więcej nieaktualnych odbiorców, stąd spadek wydajności. Poprawka: obserwator powinien odsubskrybować się przy końcu swojego CYKLU ŻYCIA (i to jest część kontraktu, nie uprzejmość), a podmiot powinien używać słabych referencji tam, gdzie to możliwe. Zasada: każde zasubskrybowanie musi mieć odpowiadające odpięcie — inaczej długo żyjący podmiot trzyma wszystkich, którzy kiedykolwiek się zapisali.""")
]


def fill() -> None:
    register(_T)
