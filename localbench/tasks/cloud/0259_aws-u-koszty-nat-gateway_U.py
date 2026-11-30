# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-u-koszty-nat-gateway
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
"""aws-u-koszty-nat-gateway — AWS: rachunek za NAT Gateway (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="aws-u-koszty-nat-gateway", domain="aws", level=6, tags=["statyczna"],
             title="AWS: rachunek za NAT Gateway (ultra hard)",
             prompt=(
                 "Trzy strefy, translator adresów w każdej, a ruch z VPC do S3 kosztuje więcej niż cała "
                 "reszta infrastruktury. Przeanalizuj rachunek i zaproponuj tańszą architekturę."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["bajt", "gb", "przetworzon", "przetworzone dane", "data processing", "za transfer"],
                 ["gateway endpoint", "gateway vpc endpoint", "endpoint s3", "darmow"],
                 ["nat", "nat gateway", "opłat", "oplat", "godzin"],
                 ["vpc endpoint", "privatelink", "interface endpoint", "endpoint"],
                 ["stref", "jedna strefa", "na strefę", "na strefe", "liczba stref"],
                 ["flow log", "cost explorer", "analiz", "monitoruj", "mierz"],
             ]),
             solution=(
                 "NAT Gateway liczy się podwójnie: opłata godzinowa za każdą instancję i — co "
                 "zwykle dominuje — opłata za każdy GB przetworzonych danych. Ruch z VPC do S3 nie "
                 "musi iść przez NAT: wystarczy endpoint typu gateway dla S3, który jest darmowy "
                 "(podłącza się do tabel tras, bez kosztu za GB). Dalej: ograniczyć liczbę stref z "
                 "NAT (NAT nie musi być w każdej AZ, jeśli nie wymagasz odporności) i mierzyć ruch "
                 "przez Flow Logs / Cost Explorer, żeby znaleźć źródło transferu."
             ),
             expect="NAT płatny za GB + godziny; Gateway VPC Endpoint do S3 darmowy; mniej stref + Flow Logs.")
]


def fill() -> None:
    register(_T)
