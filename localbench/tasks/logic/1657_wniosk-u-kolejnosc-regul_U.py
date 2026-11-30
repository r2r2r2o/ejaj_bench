# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wniosk-u-kolejnosc-regul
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
"""wniosk-u-kolejnosc-regul — Wnioskowanie: kolejność reguł zmienia wynik (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key='wniosk-u-kolejnosc-regul', domain='wnioskowanie',
             level=6,
             tags=[],
             title='Wnioskowanie: kolejność reguł zmienia wynik (U)',
             prompt='System ma dwie reguły prowadzące do przeciwnych wniosków i w zależności od uruchomienia wynik jest inny. Jak działa silnik wnioskowania i jak uzyskać przewidywalność?',
             max_tokens=1100,
             evaluator=reject_specific_claim(must_have([
                 ['priorytet', 'kolejnoś', 'kolejnos', 'konflikt'],
                 ['agenda', 'aktywacj', 'semantyk', 'strategi'],
                 ['determinizm', 'deterministyczn', 'przewidywaln', 'remis'],
                 ['testy regresyjne', 'testów regresyjnych', 'testow regresyjnych', 'wersj'],
             ]), [r'gdy dwie prowadza do sprzecznych wnioskow, wygrywa pierwsza dopasowana']),
             expect="""Nie wiadomo, jaki silnik i strategia rozstrzyga konflikt. Dopasowane reguły mogą trafić do agendy; zależnie od semantyki może wykonać się jedna albo kilka, a późniejszy zapis może nadpisać poprzedni. Pierwsza dopasowana nie wygrywa uniwersalnie. Aby uzyskać determinizm, określ politykę konfliktu, jawne priorytety i sposób rozstrzygania remisów oraz efekty działań reguł. Ustal wersje reguł i fakty wejściowe; stosuj testy regresyjne.""", solution=('Nie wiadomo, jaki silnik i strategia rozstrzyga konflikt. Dopasowane reguły '
                       'mogą trafić do agendy; zależnie od semantyki może wykonać się jedna albo '
                       'kilka, a późniejszy zapis może nadpisać poprzedni. Pierwsza dopasowana '
                       'nie wygrywa uniwersalnie. Aby uzyskać determinizm, określ politykę '
                       'konfliktu, jawne priorytety i sposób rozstrzygania remisów oraz efekty '
                       'działań reguł. Ustal wersje reguł i fakty wejściowe; stosuj testy regresyjne.'),
        )
]


def fill() -> None:
    register(_T)
