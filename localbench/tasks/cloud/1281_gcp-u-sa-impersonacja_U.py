# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=gcp-u-sa-impersonacja
# verifier_kind=consistency
# execution_requirement=none
# capability_group=infra_chmura_devops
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
             level=6,
             tags=['statyczna'],
             title='GCP: klucz konta usługi zamiast impersonacji (U)',
             prompt='Aplikacja używa pliku klucza konta usługi. Jak zastąpić go impersonacją i jakie role są potrzebne w łańcuchu?',
             max_tokens=1100,
             evaluator=_gcp_impersonation,
             solution='Zamiast PLIKU KLUCZA można użyć IMPERSONACJI: aplikacja (albo użytkownik) ma prawo wygenerować krótkotrwały TOKEN dla konta usługi, a nie trzymać jego klucz. Potrzebne są dwie warstwy UPRAWNIEŃ: tożsamość wywołująca musi mieć ROLE „Service Account Token Creator” na koncie docelowym, a samo konto usługi musi mieć role na zasobach, do których sięga. Zysk: nie ma klucza do wycieku i rotacji, a dostęp jest ograniczony w czasie i rejestrowany. Alternatywy: konto usługi przypisane do zasobu obliczeniowego albo tożsamość obciążenia dla klastrów. Zasada: klucze kont usług są ostatecznością — w łańcuchu ma być impersonacja.', expect="""Zamiast PLIKU KLUCZA można użyć IMPERSONACJI: aplikacja (albo użytkownik) ma prawo wygenerować krótkotrwały TOKEN dla konta usługi, a nie trzymać jego klucz. Potrzebne są dwie warstwy UPRAWNIEŃ: tożsamość wywołująca musi mieć ROLE „Service Account Token Creator” na koncie docelowym, a samo konto usługi musi mieć role na zasobach, do których sięga. Zysk: nie ma klucza do wycieku i rotacji, a dostęp jest ograniczony w czasie i rejestrowany. Alternatywy: konto usługi przypisane do zasobu obliczeniowego albo tożsamość obciążenia dla klastrów. Zasada: klucze kont usług są ostatecznością — w łańcuchu ma być impersonacja.""")
]


def fill() -> None:
    register(_T)
