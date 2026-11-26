"""aws-u-koszty-nat-gateway — AWS: rachunek za NAT Gateway (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="aws-u-koszty-nat-gateway", domain="aws", difficulty=5, tags=["statyczna"],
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
