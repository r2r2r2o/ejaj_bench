# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=azure-u-managed-identity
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
"""azure-u-managed-identity — Azure: sekret w konfiguracji zamiast tożsamości (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='azure-u-managed-identity', domain='azure',
             level=6,
             tags=['statyczna'],
             title='Azure: sekret w konfiguracji zamiast tożsamości (U)',
             prompt='Aplikacja łączy się z usługą za pomocą hasła zapisanego w konfiguracji. Jak to zastąpić tożsamością zarządzaną i co się zmienia w uprawnieniach?',
             max_tokens=1100,
             evaluator=must_have([
                 ['managed identity', 'tożsamość zarządzan', 'tozsamosc zarzadzan', 'msi'],
                 ['rol', 'rbac'],
                 ['sekret', 'hasło', 'haslo', 'klucz'],
                 ['token', 'zamiast', 'eliminuj', 'usuwa'],
             ]),
             solution='Tożsamość zarządzana (MANAGED IDENTITY) daje aplikacji TOKEN wystawiany przez platformę, więc znika potrzebę trzymania SEKRETU. Aplikacja otrzymuje tożsamość (systemową albo przypisaną przez użytkownika), a dostęp nadaje się przez ROLE (RBAC) na docelowym zasobie — zamiast hasła w konfiguracji. Zmiany w uprawnieniach: trzeba przyznać roli dostęp do zasobu i usunąć stary KLUCZ; rotacja przestaje być potrzebna, bo token jest krótkotrwały. W kodzie wystarczy użyć domyślnego dostawcy poświadczeń, który sam sięgnie po tożsamość. Zasada: hasła i klucze w konfiguracji ELIMINUJE się, a nie „lepiej chroni” — tożsamość ma być nadawana przez platformę.', expect="""Tożsamość zarządzana (MANAGED IDENTITY) daje aplikacji TOKEN wystawiany przez platformę, więc znika potrzebę trzymania SEKRETU. Aplikacja otrzymuje tożsamość (systemową albo przypisaną przez użytkownika), a dostęp nadaje się przez ROLE (RBAC) na docelowym zasobie — zamiast hasła w konfiguracji. Zmiany w uprawnieniach: trzeba przyznać roli dostęp do zasobu i usunąć stary KLUCZ; rotacja przestaje być potrzebna, bo token jest krótkotrwały. W kodzie wystarczy użyć domyślnego dostawcy poświadczeń, który sam sięgnie po tożsamość. Zasada: hasła i klucze w konfiguracji ELIMINUJE się, a nie „lepiej chroni” — tożsamość ma być nadawana przez platformę.""")
]


def fill() -> None:
    register(_T)
