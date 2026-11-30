# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=k8s-podstawy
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
"""k8s-podstawy — Kubernetes: Pod, Deployment, Service (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="k8s-podstawy", domain="kubernetes", kind="text", level=1,
             tags=["statyczna"],
             title="Kubernetes: Pod, Deployment, Service (banalne)",
             prompt=("Opisz trzy podstawowe obiekty Kubernetes: najmniejszą jednostkę uruchomieniową, "
                     "kontroler pilnujący zadanej liczby kopii oraz obiekt sieciowy. Wskaż, który "
                     "z nich sam odtwarza zniszczone instancje, a który daje niezmienny punkt "
                     "wejścia. Podaj ich nazwy."),
             max_tokens=500,
             evaluator=must_have([
                 [["pod"]],
                 [["deployment", "replicaset"]],
                 [["service"]],
                 # "odtwarza"/"utrzymuje" były w promptcie — zamienione na synonimy techniczne
                 [["replikacj", "replica set", "replicaset", "samoczynn", "uzupełnia"]],
                 [["cluster ip", "clusterip", "dns", "load balanc", "wirtualn"]],
             ]),
             expect="Pod to najmniejsza jednostka (kontenery dzielące sieć). Deployment zarządza "
                    "ReplicaSetem i odtwarza Pody do zadanej liczby replik. Service daje stały adres "
                    "DNS i równoważy ruch między Pody (ich IP się zmieniają).",
             solution="Pod = kontenery na wspólnej sieci. Deployment pilnuje liczby replik i odtwarza "
                      "Pody po awarii (przez ReplicaSet). Service to stabilny adres DNS + load "
                      "balancing na zmieniające się Pody.")
]


def fill() -> None:
    register(_T)
