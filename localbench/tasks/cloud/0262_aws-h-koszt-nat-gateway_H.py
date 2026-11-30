# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-h-koszt-nat-gateway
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
"""aws-h-koszt-nat-gateway — AWS: koszt NAT Gateway a ruch w VPC (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='aws-h-koszt-nat-gateway', domain='aws', level=4, tags=["edge"],
             title='AWS: koszt NAT Gateway a ruch w VPC (H)',
             prompt='Aplikacja w prywatnej podsieci pobiera duże pliki z S3 i rachunek za NAT Gateway jest ogromny. Co jest przyczyną i jak to naprawić bez wystawiania podsieci do internetu?',
             max_tokens=900,
             evaluator=must_have([
                 ['vpc endpoint', 'gateway endpoint', 'bezpłatny', 'bezplatny'],
                 ['przetwarzanie', 'gigabajt', 'za ruch', 'opłata za dane', 'oplata za dane'],
                 ['trasa do s3', 'ruch do s3', 'zostaje w sieci aws'],
                 ['wewnętrzn', 'wewnetrzn', 'zostaje w sieci', 'nie opuszcza aws'],
             ]),
             solution='NAT Gateway pobiera opłatę ZA PRZETWORZONE DANE (za gigabajt w obie strony), a każdy request do S3 z prywatnej podsieci przechodzi przez niego, jeśli nie ma innej trasy — dlatego duży ruch do S3 generuje ogromny rachunek. Naprawa: VPC ENDPOINT dla S3. Typ GATEWAY jest bezpłatny i dodaje trasę do S3 bezpośrednio z tabeli routingu (ruch do S3 ZOSTAJE W SIECI AWS); typ INTERFACE daje prywatny adres w podsieci, ale liczy się za godziny i przetworzone dane — przy S3 wybierz GATEWAY. To samo dotyczy DynamoDB. Podsieć pozostaje prywatna, więc warunek bezpieczeństwa jest spełniony.',
             expect="""Ruch do S3 idzie przez NAT Gateway (opłata za dane). Naprawa: VPC Gateway Endpoint dla S3 — darmowy, ruch zostaje wewnątrz AWS.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wewnętrzn, wewnetrzn, zostaje w sieci, nie opuszcza aws.""")
]


def fill() -> None:
    register(_T)
