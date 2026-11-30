# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=soap-u-ws-security
# verifier_kind=rubric_judge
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
"""soap-u-ws-security — SOAP: uwierzytelnianie w nagłówku a bezpieczeństwo (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='soap-u-ws-security', domain='soap',
             level=6,
             tags=['statyczna'],
             title='SOAP: uwierzytelnianie w nagłówku a bezpieczeństwo (U)',
             prompt='Usługa SOAP wymaga uwierzytelnienia, a zespół dopisuje nazwę użytkownika i hasło do treści żądania. Co jest nie tak i jakie są poprawne warianty?',
             max_tokens=1100,
             evaluator=must_have([
                 ['ws-security', 'wss', 'wsse', 'nagłówk'],
                 ['hasło', 'haslo', 'plain', 'jawn'],
                 ['podpis', 'szyfrowan', 'podpisan', 'certyfikat'],
                 ['https', 'tls', 'transport'],
             ]),
             solution='Dopisanie DANYCH do treści żądania jest niepoprawne: uwierzytelnienie należy do NAGŁÓWKA bezpieczeństwa (WS-SECURITY albo nagłówki HTTP), a nie do ładunku, bo tylko wtedy da się je poddać obróbce przez warstwę protokołu. Hasło przesyłane JAWNIE w komunikacie jest niebezpieczne — potrzebny jest HTTPS/TLS w warstwie TRANSPORTU, a przy wyższych wymaganiach PODPIS i SZYFROWANIE części komunikatu (WS-Security z certyfikatami). Poprawne warianty: uwierzytelnienie w nagłówku z hasłem (tylko po TLS), token (SAML albo binarny), podpisany element z kluczem. Zasada: nie wymyślać własnego schematu — korzystać z WS-Security i TLS, a dane logowania trzymać w nagłówku, nie w treści.', expect="""Dopisanie DANYCH do treści żądania jest niepoprawne: uwierzytelnienie należy do NAGŁÓWKA bezpieczeństwa (WS-SECURITY albo nagłówki HTTP), a nie do ładunku, bo tylko wtedy da się je poddać obróbce przez warstwę protokołu. Hasło przesyłane JAWNIE w komunikacie jest niebezpieczne — potrzebny jest HTTPS/TLS w warstwie TRANSPORTU, a przy wyższych wymaganiach PODPIS i SZYFROWANIE części komunikatu (WS-Security z certyfikatami). Poprawne warianty: uwierzytelnienie w nagłówku z hasłem (tylko po TLS), token (SAML albo binarny), podpisany element z kluczem. Zasada: nie wymyślać własnego schematu — korzystać z WS-Security i TLS, a dane logowania trzymać w nagłówku, nie w treści.""")
]


def fill() -> None:
    register(_T)
