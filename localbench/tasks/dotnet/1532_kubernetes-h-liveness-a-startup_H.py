"""kubernetes-h-liveness-a-startup — Kubernetes: liveness a wolny start (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='kubernetes-h-liveness-a-startup', domain='kubernetes', difficulty=3, tags=["edge", "statyczna"],
             title='Kubernetes: liveness a wolny start (H)',
             prompt='Aplikacja startuje 90 sekund, a po wdrożeniu jest restartowana w pętli. Co jest przyczyną i jaka sonda to naprawia?',
             max_tokens=900,
             evaluator=must_have([
                 ['liveness', 'livenessprobe'],
                 ['startup', 'startupprobe'],
                 ['initialdelay', 'opoznien', 'opóźnien', 'failurethreshold', 'progow'],
                 ['readiness', 'gotowosc', 'gotowości', 'nie zabijaj', 'nie restartuj'],
             ]),
             solution='LIVENESS probe mówi „czy proces żyje”, a jej porażka powoduje RESTART kontenera. Jeśli aplikacja potrzebuje 90 sekund na start, a sonda ma initialDelaySeconds 10 i trzy próby po 5 sekund, Kubernetes uzna ją za martwą i zabije, zanim wstanie — stąd pętla restartów. Rozwiązania: (1) startupProbe — do jej sukcesu liveness i readiness są WSTRZYMANE, więc wolny start nie jest karany; (2) zwiększenie failureThreshold/initialDelaySeconds w liveness. Sonda READINESS ma inne zadanie: decyduje o wysyłaniu ruchu, nie o restarcie — jej porażka tylko wyłącza pod z usługi, więc nie zabija procesu. Reguła: liveness sprawdza tylko „czy się zawiesił”, nigdy „czy już gotowy do pracy”; do tego drugiego służą readiness i startup. Sprawdzaj też kubectl describe pod — w Events widać wprost „Liveness probe failed: …”.',
             expect='Liveness zabija kontener, zanim aplikacja wstanie. Dodaj startupProbe (wstrzymuje liveness/readiness) i rozdziel role sond: readiness = ruch, liveness = zawieszenie.')
]


def fill() -> None:
    register(_T)
