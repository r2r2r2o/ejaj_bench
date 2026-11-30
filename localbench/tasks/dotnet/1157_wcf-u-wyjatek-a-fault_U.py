# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wcf-u-wyjatek-a-fault
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""wcf-u-wyjatek-a-fault — WCF: wyjątek po stronie usługi nie dociera do klienta (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='wcf-u-wyjatek-a-fault', domain='wcf',
             level=6,
             tags=['statyczna'],
             title='WCF: wyjątek po stronie usługi nie dociera do klienta (U)',
             prompt='Usługa rzuca wyjątek domenowy, a klient dostaje ogólny błąd komunikacji bez szczegółów. Dlaczego i jak przekazać błąd w kontrolowany sposób?',
             max_tokens=1100,
             evaluator=must_have([
                 ['faultcontract', 'fault', 'soap fault'],
                 ['enabledetail', 'includeexceptiondetail', 'szczegół', 'szczegol'],
                 ['kontrakt', 'contract', 'atrybut'],
                 ['try', 'catch', 'fasada', 'opakuj'],
             ]),
             solution='Domyślnie szczegóły wyjątków nie są przesyłane, bo mogłyby ujawnić informacje o wnętrzu usługi — klient dostaje SOAP FAULT bez danych. Poprawne rozwiązanie to KONTRAKT błędu: zdefiniować typ błędu i oznaczyć operację atrybutem FAULTCONTRACT, a w usłudze przechwycić wyjątek i zgłosić FAULT z danymi domenowymi. Szczegóły techniczne można włączyć parametrem IncludeExceptionDetailInFaults, ale tylko w środowisku testowym — na produkcji to luka w bezpieczeństwie. Zasada: błąd domenowy jest częścią KONTRAKTU, a nie ukrytym wyjątkiem; klient powinien rozróżniać błędy biznesowe od awarii komunikacji.', expect="""Domyślnie szczegóły wyjątków nie są przesyłane, bo mogłyby ujawnić informacje o wnętrzu usługi — klient dostaje SOAP FAULT bez danych. Poprawne rozwiązanie to KONTRAKT błędu: zdefiniować typ błędu i oznaczyć operację atrybutem FAULTCONTRACT, a w usłudze przechwycić wyjątek i zgłosić FAULT z danymi domenowymi. Szczegóły techniczne można włączyć parametrem IncludeExceptionDetailInFaults, ale tylko w środowisku testowym — na produkcji to luka w bezpieczeństwie. Zasada: błąd domenowy jest częścią KONTRAKTU, a nie ukrytym wyjątkiem; klient powinien rozróżniać błędy biznesowe od awarii komunikacji.""")
]


def fill() -> None:
    register(_T)
