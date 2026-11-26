"""k8s-deployment-yaml — Kubernetes: manifest Deployment z probes

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="k8s-deployment-yaml", domain="kubernetes", kind="text", difficulty=2,
             tags=["statyczna"],
             title="Kubernetes: manifest Deployment z probes",
             prompt=("Napisz manifest Deployment: 3 repliki, obraz `app:1.2`, limity CPU i RAM "
                     "oraz DWIE sondy na ścieżce `/health` — jedną sprawdzającą gotowość do "
                     "przyjmowania ruchu, drugą sprawdzającą żywotność procesu. Wyjaśnij różnicę "
                     "między nimi (kiedy Kubernetes reaguje restartem, a kiedy odcina ruch)."),
             max_tokens=1250,
             evaluator=must_have([
                 [["replicas"]],
                 [["readinessprobe"]],
                 [["livenessprobe"]],
                 [["resources", "limits", "requests"]],
                 [["httpget", "/health", "health"]],
             ]),
             expect="readinessProbe mówi, kiedy Pod może przyjmować ruch (nie przechodzi → wyłączony "
                    "z Service, ale żyje). livenessProbe mówi, czy proces żyje (nie przechodzi → "
                    "restart kontenera). Deployment z replicas: 3, resources.limits i probes na /health.",
             solution=("```yaml\napiVersion: apps/v1\nkind: Deployment\nmetadata:\n  name: app\n"
                       "spec:\n  replicas: 3\n  selector:\n    matchLabels: {app: app}\n"
                       "  template:\n    metadata:\n      labels: {app: app}\n    spec:\n"
                       "      containers:\n        - name: app\n          image: app:1.2\n"
                       "          resources:\n            limits: {cpu: 500m, memory: 256Mi}\n"
                       "          readinessProbe:\n            httpGet: {path: /health, port: 8080}\n"
                       "          livenessProbe:\n            httpGet: {path: /health, port: 8080}\n```\n"
                       "readiness: gdy sonda nie przechodzi, Pod nie przyjmuje ruchu z Service. "
                       "liveness: niepowodzenie może spowodować restart kontenera."))
]


def fill() -> None:
    register(_T)
