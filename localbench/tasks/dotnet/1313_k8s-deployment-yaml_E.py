# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=k8s-deployment-yaml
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""k8s-deployment-yaml — Kubernetes: manifest Deployment z probes

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="k8s-deployment-yaml", domain="kubernetes", kind="text", level=2,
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
             expect="```yaml\napiVersion: apps/v1\nkind: Deployment\nmetadata:\n  name: app\nspec:\n  replicas: 3\n  selector:\n    matchLabels: {app: app}\n  template:\n    metadata:\n      labels: {app: app}\n    spec:\n      containers:\n        - name: app\n          image: app:1.2\n          resources:\n            limits: {cpu: 500m, memory: 256Mi}\n          readinessProbe:\n            httpGet: {path: /health, port: 8080}\n          livenessProbe:\n            httpGet: {path: /health, port: 8080}\n```\nreadinessProbe: Pod nie przyjmuje ruchu, gdy sonda nie przechodzi (odcina ruch, nie restartuje). livenessProbe: Kubernetes restartuje kontener, gdy proces nie odpowiada.",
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
