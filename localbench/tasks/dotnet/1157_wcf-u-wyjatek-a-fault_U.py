"""wcf-u-wyjatek-a-fault — WCF: wyjątek po stronie usługi nie dociera do klienta (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='wcf-u-wyjatek-a-fault', domain='wcf',
             difficulty=5,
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
             solution='Domyślnie szczegóły wyjątków nie są przesyłane, bo mogłyby ujawnić informacje o wnętrzu usługi — klient dostaje SOAP FAULT bez danych. Poprawne rozwiązanie to KONTRAKT błędu: zdefiniować typ błędu i oznaczyć operację atrybutem FAULTCONTRACT, a w usłudze przechwycić wyjątek i zgłosić FAULT z danymi domenowymi. Szczegóły techniczne można włączyć parametrem IncludeExceptionDetailInFaults, ale tylko w środowisku testowym — na produkcji to luka w bezpieczeństwie. Zasada: błąd domenowy jest częścią KONTRAKTU, a nie ukrytym wyjątkiem; klient powinien rozróżniać błędy biznesowe od awarii komunikacji.')
]


def fill() -> None:
    register(_T)
