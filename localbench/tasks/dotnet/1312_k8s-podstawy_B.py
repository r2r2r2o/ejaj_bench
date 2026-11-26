"""k8s-podstawy — Kubernetes: Pod, Deployment, Service (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="k8s-podstawy", domain="kubernetes", kind="text", difficulty=1,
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
