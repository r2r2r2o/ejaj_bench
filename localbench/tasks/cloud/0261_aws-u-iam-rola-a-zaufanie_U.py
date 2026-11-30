# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-u-iam-rola-a-zaufanie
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
"""aws-u-iam-rola-a-zaufanie — AWS: rola istnieje, a dostęp jest odmawiany (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='aws-u-iam-rola-a-zaufanie', domain='aws',
             level=6,
             tags=[],
             title='AWS: rola istnieje, a dostęp jest odmawiany (U)',
             prompt='Rola IAM ma politykę zezwalającą na odczyt z konkretnego zasobu, ale wywołanie kończy się odmową. Polityka wygląda poprawnie. Od czego zacząć diagnozę i jakie warstwy sprawdzić?',
             max_tokens=1100,
             evaluator=must_have([
                 ['polityka zaufania', 'polityke zaufania', 'bez niej'],
                 ['warstwy uprawnień', 'warstwy uprawnien', 'konflikt między warstwami', 'czwarta'],
                 ['bucket', 'kolejka', 's3', 'kms', 'granice'],
                 ['symulacji uprawnień', 'symulacji uprawnien', 'wskazuje, która', 'komunikat odmowy'],
             ]),
             solution='Odmowa mimo poprawnej polityki to zwykle konflikt między WARSTWAMI uprawnień. Pierwsza warstwa: POLITYKA ZAUFANIA roli — bez niej podmiot nie może jej przejąć (Assumerole). Druga: polityka tożsamości (ta, którą sprawdzono) i jej warunek — może wymagać MFA, źródła albo znacznika sesji. Trzecia: POLITYKA ZASOBU — bucket czy kolejka mogą mieć własną politykę, która nie zezwala tej roli, a przy S3 do tego dochodzi KMS. Czwarta: granice (permissions boundary, SCP organizacji) i WARUNEK regionu albo źródła. Diagnostyka: narzędzie do symulacji uprawnień i odczyt komunikatu odmowy, który wskazuje, która POLITYKA odmówiła. Dopiero potem poprawki — dodawanie kolejnych zezwoleń po omacku tylko rozszerza dostęp bez rozwiązania problemu.', expect="""Odmowa mimo poprawnej polityki to zwykle konflikt między WARSTWAMI uprawnień. Pierwsza warstwa: POLITYKA ZAUFANIA roli — bez niej podmiot nie może jej przejąć (Assumerole). Druga: polityka tożsamości (ta, którą sprawdzono) i jej warunek — może wymagać MFA, źródła albo znacznika sesji. Trzecia: POLITYKA ZASOBU — bucket czy kolejka mogą mieć własną politykę, która nie zezwala tej roli, a przy S3 do tego dochodzi KMS. Czwarta: granice (permissions boundary, SCP organizacji) i WARUNEK regionu albo źródła. Diagnostyka: narzędzie do symulacji uprawnień i odczyt komunikatu odmowy, który wskazuje, która POLITYKA odmówiła. Dopiero potem poprawki — dodawanie kolejnych zezwoleń po omacku tylko rozszerza dostęp bez rozwiązania problemu.""")
]


def fill() -> None:
    register(_T)
