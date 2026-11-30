# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kubernetes-h-liveness-a-startup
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
"""kubernetes-h-liveness-a-startup — Kubernetes: liveness a wolny start (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='kubernetes-h-liveness-a-startup', domain='kubernetes', level=4, tags=["edge", "statyczna"],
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
             expect="""Liveness zabija kontener, zanim aplikacja wstanie. Dodaj startupProbe (wstrzymuje liveness/readiness) i rozdziel role sond: readiness = ruch, liveness = zawieszenie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: initialdelay, opoznien, opóźnien, failurethreshold, progow.""")
]


def fill() -> None:
    register(_T)
