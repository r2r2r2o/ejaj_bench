"""k8s-v-probe-a-ruchu — Kubernetes: gotowość a ruch do poda (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='k8s-v-probe-a-ruchu', domain='kubernetes',
             difficulty=4,
             tags=['statyczna'],
             title='Kubernetes: gotowość a ruch do poda (V)',
             prompt='Nowy pod wstaje, ale nie dostaje ruchu, choć proces nasłuchuje. Kontrola żywotności przechodzi. Co decyduje o wysłaniu ruchu i jak to sprawdzić?',
             max_tokens=950,
             evaluator=must_have([
                 ['gotowo', 'gotowos', 'readiness'],
                 ['liveness', 'żywotnoś', 'zywotnos'],
                 ['endpoint', 'usług', 'uslug', 'serwis'],
                 ['service', 'selektor', 'label', 'etykiet', 'port'],
             ]),
             solution='O wysyłaniu ruchu decyduje GOTOWOŚĆ (readiness), a nie żywotność (liveness): dopóki pod nie jest gotowy, nie trafia do ENDPOINTÓW USŁUGI, nawet jeśli proces działa i odpowiada na kontrolę żywotności. Sprawdzenie: stan gotowości poda, jego wpis w endpointach USŁUGI, poprawność SELEKTORA i ETYKIET oraz zgodność PORTU w usłudze z portem kontenera. Częste przyczyny: kontrola gotowości sprawdza złą ścieżkę (dostaje 404) albo za krótki czas oczekiwania przy wolnym starcie. Naprawa: poprawna ścieżka i progi, a przy długim starcie osobna kontrola startowa. Zasada: liveness mówi „restartuj”, readiness „wysyłaj ruch” — mylenie ich kończy się restartami działającej aplikacji.',
             expect='O wysyłaniu ruchu decyduje GOTOWOŚĆ (readiness), a nie żywotność (liveness): dopóki pod nie jest gotowy, nie trafia do ENDPOINTÓW USŁUGI, nawet jeśli proces działa i odpowiada na kontrolę żywotności.')
]


def fill() -> None:
    register(_T)
