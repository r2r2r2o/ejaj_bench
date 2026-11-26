"""aws-vpc-route — VPC: dostęp do S3 bez NAT

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="aws-vpc-route", domain="aws", difficulty=3, lang="pl",
        title="VPC: dostęp do S3 bez NAT",
        prompt=(
            "Instancje w prywatnej podsieci (bez NAT Gateway) mają uzyskać dostęp do S3. "
            "Podaj nazwę mechanizmu AWS, który to umożliwia, i gdzie się go konfiguruje (2-3 zdania)."
        ),
        max_tokens=350,
        evaluator=any_group([["vpc endpoint", "gateway endpoint", "privatelink", "endpoint"], ["route table", "tablic", "rut"], ["s3"]]),
        expect="VPC Gateway Endpoint dla S3 + wpis w route table podsieci",
    )
]


def fill() -> None:
    register(_T)
