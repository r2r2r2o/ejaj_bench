"""gcp-u-sa-impersonacja — GCP: klucz konta usługi zamiast impersonacji (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _gcp_impersonation(text: str, _reference: str = '') -> tuple[float, str]:
    from localbench.util import fold_diacritics
    import re
    body = fold_diacritics((text or '').lower())
    creator = any(x in body for x in ('tokencreator', 'token creator', 'iam.serviceaccounts.getaccesstoken'))
    token = any(x in body for x in ('token', 'krotkotrwal'))
    target = bool(re.search(r'(?:konto\s+uslug\w*|service\s+account|tozsamosc\s+docelow\w*)[^.\n]{0,100}(?:rol\w*|uprawnien\w*)[^.\n]{0,60}(?:zasob\w*|bucket\w*|resource\w*)', body))
    if creator and token and target:
        return 1.0, 'tożsamość wywołująca i uprawnienia konta docelowego'
    return (0.5 if creator and token else 0.0), 'brak warstwy uprawnień docelowego konta do zasobów'

_T: list[Task] = [
    Task(key='gcp-u-sa-impersonacja', domain='gcp',
             difficulty=5,
             tags=['statyczna'],
             title='GCP: klucz konta usługi zamiast impersonacji (U)',
             prompt='Aplikacja używa pliku klucza konta usługi. Jak zastąpić go impersonacją i jakie role są potrzebne w łańcuchu?',
             max_tokens=1100,
             evaluator=_gcp_impersonation,
             solution='Zamiast PLIKU KLUCZA można użyć IMPERSONACJI: aplikacja (albo użytkownik) ma prawo wygenerować krótkotrwały TOKEN dla konta usługi, a nie trzymać jego klucz. Potrzebne są dwie warstwy UPRAWNIEŃ: tożsamość wywołująca musi mieć ROLE „Service Account Token Creator” na koncie docelowym, a samo konto usługi musi mieć role na zasobach, do których sięga. Zysk: nie ma klucza do wycieku i rotacji, a dostęp jest ograniczony w czasie i rejestrowany. Alternatywy: konto usługi przypisane do zasobu obliczeniowego albo tożsamość obciążenia dla klastrów. Zasada: klucze kont usług są ostatecznością — w łańcuchu ma być impersonacja.')
]


def fill() -> None:
    register(_T)
