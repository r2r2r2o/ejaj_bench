"""k8s-svc-typ-clusterip — Kubernetes: typy Service i Ingress

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="k8s-svc-typ-clusterip", domain="kubernetes", kind="text", difficulty=2,
             tags=["statyczna"],
             title="Kubernetes: typy Service i Ingress",
             prompt=("W Kubernetes dostęp do usługi można wystawić na trzy sposoby: tylko wewnątrz "
                     "klastra, przez port na każdym węźle, albo przez zewnętrzny balanser. Nazwij te "
                     "trzy typy i opisz różnice. Do czego służy dodatkowy obiekt warstwy HTTP i "
                     "dlaczego zwykle wystarcza on zamiast osobnego balansera dla każdej usługi?"),
             max_tokens=1000,
             evaluator=must_have([
                 [["clusterip"]],
                 [["nodeport"]],
                 [["loadbalancer"]],
                 [["ingress", "ingres"]],
                 [["http", "host", "routing", "sciezk", "tls"]],
             ]),
             expect="ClusterIP: wewnętrzny adres w klastrze. NodePort: wystawia port na każdym "
                    "węźle (30000-32767) — do testów. LoadBalancer: jeden zewnętrzny LB na usługę "
                    "(kosztowny). Ingress to jedno wejście HTTP(S) z routingiem po hoście/ścieżce "
                    "i TLS — jeden LB obsługuje wiele usług.",
             solution="ClusterIP: tylko wewnątrz klastra. NodePort: port na każdym węźle, do "
                      "debugowania. LoadBalancer: zewnętrzny LB per usługa (drogi). Ingress: jedno "
                      "wejście HTTP z routingiem po host/ścieżce i TLS, więc nie potrzebujesz "
                      "LB na każdą usługę.")
]


def fill() -> None:
    register(_T)
