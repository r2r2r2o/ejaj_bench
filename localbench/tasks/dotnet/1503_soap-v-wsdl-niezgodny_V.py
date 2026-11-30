# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=soap-v-wsdl-niezgodny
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""soap-v-wsdl-niezgodny — SOAP: klient wygenerowany z innej wersji WSDL (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='soap-v-wsdl-niezgodny', domain='soap',
             level=5,
             tags=['statyczna'],
             title='SOAP: klient wygenerowany z innej wersji WSDL (V)',
             prompt='Usługa działa, a klient wysyła żądanie, które serwer odrzuca jako niepoprawne. WSDL jest dostępny. Co najczęściej się nie zgadza i jak sprawdzić?',
             max_tokens=950,
             evaluator=must_have([
                 ['wsdl'],
                 ['namespace', 'przestrzeń nazw', 'przestrzen nazw'],
                 ['generuj', 'wygenerowan', 'regeneracj', 'odśwież', 'odswiez'],
                 ['wersj', 'schemat', 'xsd', 'kontrakt'],
             ]),
             solution='Najczęściej nie zgadza się KONTRAKT: klient został WYGENEROWANY z innej WERSJI WSDL albo innego SCHEMATU (XSD), więc elementy mają inne NAMESPACE, inną kolejność albo inne typy. SOAP jest czuły na przestrzeń nazw — ta sama nazwa w innym NAMESPACE to inny element, a serwer odrzuca żądanie jako niepoprawne, bez wyjaśnienia. Diagnostyka: porównać WSDL, z którego wygenerowano klienta, z tym publikowanym obecnie; sprawdzić komunikaty walidacji po stronie serwera. Naprawa: REGENERACJA klienta z aktualnego WSDL (albo uzgodnienie wersji kontraktu) i ponowne wdrożenie. Zasada: przy SOAP traktować WSDL jak wersjonowany KONTRAKT, a nie dokumentację — każda zmiana wymaga regeneracji klientów.',
             expect='Najczęściej nie zgadza się KONTRAKT: klient został WYGENEROWANY z innej WERSJI WSDL albo innego SCHEMATU (XSD), więc elementy mają inne NAMESPACE, inną kolejność albo inne typy.')
]


def fill() -> None:
    register(_T)
