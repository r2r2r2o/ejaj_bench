"""aws-h-s3-vs-ebs — AWS: S3 a EBS — co do czego (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="aws-h-s3-vs-ebs", domain="aws", difficulty=3, tags=["edge", "statyczna"],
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
             expect="EBS przypięty do jednej AZ/instancji; współdzielone pliki → S3 lub EFS/FSx.")
]


def fill() -> None:
    register(_T)
