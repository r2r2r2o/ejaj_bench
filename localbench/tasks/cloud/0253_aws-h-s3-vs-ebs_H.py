# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-h-s3-vs-ebs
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
"""aws-h-s3-vs-ebs — AWS: S3 a EBS — co do czego (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="aws-h-s3-vs-ebs", domain="aws", level=4, tags=["edge", "statyczna"],
             title="AWS: S3 a EBS — co do czego (hard)",
             prompt=(
                 "Trzy instancje EC2 w różnych strefach mają czytać te same pliki aplikacji. Kolega radzi "
                 "„podłącz ten sam wolumen EBS do wszystkich”. Wyjaśnij, dlaczego to nie zadziała, "
                 "i co zrobić."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["przywiązany", "przywiaza", "jednej stref", "jednej instancji", "ebs nie jest współdziel"],
                 ["stref", "az", "strefy dostępności", "strefie"],
                 ["s3", "efs", "fsx", "system plików", "system plikow"],
                 ["współdzielon", "wspoldzielon", "wspólny", "wspolny", "wiele instancji"],
             ]),
             solution=(
                 "Wolumen EBS jest przywiązany do JEDNEJ strefy dostępności i w praktyce do jednej "
                 "instancji (io1/io2 z Multi-Attach to wyjątek w obrębie jednej strefy, nie w "
                 "trzech). Nie da się go „podłączyć do wszystkich”. Dla współdzielonych plików "
                 "między wieloma instancjami i strefami używa się S3 (obiektowy, najlepszy) albo "
                 "EFS/FSx (współdzielony system plików)."
             ),
             expect="""EBS przypięty do jednej AZ/instancji; współdzielone pliki → S3 lub EFS/FSx.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: przywiązany, przywiaza, jednej stref, jednej instancji, ebs nie jest współdziel.""")
]


def fill() -> None:
    register(_T)
