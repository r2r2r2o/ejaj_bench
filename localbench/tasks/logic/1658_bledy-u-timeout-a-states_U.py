# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bledy-u-timeout-a-states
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
"""bledy-u-timeout-a-states — Błędy: limit czasu zabija poprawną operację (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='bledy-u-timeout-a-states', domain='bledy',
             level=6,
             tags=[],
             title='Błędy: limit czasu zabija poprawną operację (U)',
             prompt='Operacja przekracza limit czasu u klienta, ale kończy się po stronie serwera poprawnie. Klient raportuje błąd, a stan zdążył się zmienić. Jak to obsłużyć?',
             max_tokens=1100,
             evaluator=must_have([
                 ['timeout', 'limit czasu', 'przekroczeni'],
                 ['nie znaczy', 'nie wiadomo', 'stan nieostateczn', 'nieostateczn'],
                 ['odpyt', 'sprawdz', 'status', 'wynik', 'potwierdzen'],
                 ['kompensacj', 'wycof', 'idempotent', 'ponow'],
             ]),
             solution='Timeout to brak odpowiedzi, a nie brak wykonania: serwer mógł zakończyć operację POPRAWNIE, a klient tego nie wie. Dlatego nie wolno traktować błędu limitu czasu jako porażki i cofać po omacku. Poprawnie: po timeoucie ODPYTAĆ o STATUS operacji (jeśli system prowadzi identyfikator operacji), a przy braku takiej możliwości — ponowić operację ZABEZPIECZONĄ kluczem idempotencji albo wykonać KOMPENSACJĘ opartą na sprawdzonym stanie. Wniosek: stan po timeoucie jest NIEOSTATECZNY i trzeba go ustalić, zanim podejmie się decyzję. Zasada: brak odpowiedzi to brak wiedzy, nie dowód niepowodzenia.', expect="""Timeout to brak odpowiedzi, a nie brak wykonania: serwer mógł zakończyć operację POPRAWNIE, a klient tego nie wie. Dlatego nie wolno traktować błędu limitu czasu jako porażki i cofać po omacku. Poprawnie: po timeoucie ODPYTAĆ o STATUS operacji (jeśli system prowadzi identyfikator operacji), a przy braku takiej możliwości — ponowić operację ZABEZPIECZONĄ kluczem idempotencji albo wykonać KOMPENSACJĘ opartą na sprawdzonym stanie. Wniosek: stan po timeoucie jest NIEOSTATECZNY i trzeba go ustalić, zanim podejmie się decyzję. Zasada: brak odpowiedzi to brak wiedzy, nie dowód niepowodzenia.""")
]


def fill() -> None:
    register(_T)
