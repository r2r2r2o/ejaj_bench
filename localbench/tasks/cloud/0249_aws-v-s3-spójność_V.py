# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-v-s3-spójność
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""aws-v-s3-spójność — AWS: spójność listowania S3 (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="aws-v-s3-spójność", domain="aws", level=5, tags=["statyczna"],
             title="AWS: spójność listowania S3 (very hard)",
             prompt=(
                 "Po `PUT` obiektu do S3 aplikacja od razu robi `LIST` i nie widzi "
                 "nowego obiektu. Właściciel mówi: „S3 jest strongly consistent, więc "
                 "to niemożliwe”.\n"
                 "a) Co jest prawdą o spójności S3?\n"
                 "b) Podaj dwie przyczyny, które NIE są spójnością.\n"
                 "c) Jak sprawdzić obiekt bez listowania?"
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["strongly consistent", "silna spójność", "silna spojnosc", "od 2020", "read-after-write"],
                 ["uprawnien", "polityk", "iam", "permission"],
                 ["prefiks", "katalog", "właściw", "wlasciw", "klucz", "s3://"],
                 ["replication", "replikacj", "inny region"],
                 ["head", "getobject", "head_object", "headobject"],
             ]),
             solution=(
                 'a) Od grudnia 2020 S3 ma strong read-after-write consistency dla '
                 'nowych PUT i LIST — właściciel ma rację co do modelu.\n'
                 'b) Najczęstsze przyczyny: (1) `LIST` patrzy na inny prefiks/klucz '
                 'niż `PUT` (literówka, brakujący ukośnik), (2) brak uprawnienia '
                 '`s3:ListBucket` (lista zwraca pusty wynik bez błędu — częsta pułapka), '
                 '(3) `PUT` poszedł do innego bucketu/regionu albo przez replikację.\n'
                 'c) `HeadObject` / `GetObject` na dokładny klucz — oba są strongly '
                 'consistent i nie wymagają ListBucket.'
             ),
             expect="S3 jest strongly consistent; sprawdź prefiks, ListBucket, region; użyj HeadObject.")
]


def fill() -> None:
    register(_T)
