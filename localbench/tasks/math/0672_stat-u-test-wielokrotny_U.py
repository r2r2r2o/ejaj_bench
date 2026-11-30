# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-u-test-wielokrotny
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""stat-u-test-wielokrotny — Statystyka: wiele testów bez korekty (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='stat-u-test-wielokrotny', domain='statystyka',
             level=6,
             tags=[],
             title='Statystyka: wiele testów bez korekty (U)',
             prompt='Zespół porównuje dwadzieścia wariantów i znajduje jeden „istotny” wynik. Czy to dowód? Jak policzyć ryzyko i co zrobić?',
             max_tokens=1100,
             evaluator=must_have([
                 ['wielokrotn', 'wielokrotnego', 'wielu testów', 'wielu testow'],
                 ['fałszyw', 'falszyw', 'przypadk', 'losow'],
                 ['korekt', 'bonferroni', 'holm', 'fdr', 'benjamini'],
                 ['poziom istotnoś', 'poziomu istotnosci', 'alfa', 'α', '0,05'],
             ]),
             solution='Przy DWUDZIESTU niezależnych testach na poziomie istotności 0,05 oczekujemy jednego FAŁSZYWEGO trafienia nawet wtedy, gdy żaden wariant naprawdę nie działa — prawdopodobieństwo co najmniej jednego wynosi około 64%. Sam „istotny” wynik bez KOREKTY na WIELOKROTNOŚĆ nie jest więc dowodem. Poprawki: korekta Bonferroniego (podzielić POZIOM ISTOTNOŚCI przez liczbę testów), metoda Holma (mocniejsza, krokowa) albo kontrola odsetka fałszywych odkryć (FDR, Benjamini-Hochberg) przy wielu porównaniach eksploracyjnych. Dodatkowo: potwierdzić wynik na nowych danych i podać przedział ufności, a nie tylko wartość p.', expect="""Przy DWUDZIESTU niezależnych testach na poziomie istotności 0,05 oczekujemy jednego FAŁSZYWEGO trafienia nawet wtedy, gdy żaden wariant naprawdę nie działa — prawdopodobieństwo co najmniej jednego wynosi około 64%. Sam „istotny” wynik bez KOREKTY na WIELOKROTNOŚĆ nie jest więc dowodem. Poprawki: korekta Bonferroniego (podzielić POZIOM ISTOTNOŚCI przez liczbę testów), metoda Holma (mocniejsza, krokowa) albo kontrola odsetka fałszywych odkryć (FDR, Benjamini-Hochberg) przy wielu porównaniach eksploracyjnych. Dodatkowo: potwierdzić wynik na nowych danych i podać przedział ufności, a nie tylko wartość p.""")
]


def fill() -> None:
    register(_T)
