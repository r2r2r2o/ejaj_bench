# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=azure-v-queue-widocznosc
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
"""azure-v-queue-widocznosc — Azure: komunikat kolejki przetworzony dwa razy (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='azure-v-queue-widocznosc', domain='azure',
             level=5,
             tags=['statyczna'],
             title='Azure: komunikat kolejki przetworzony dwa razy (V)',
             prompt='Własny konsument Azure Storage Queue przetwarza komunikat, a przy dłuższym zadaniu ten sam komunikat wraca i jest przetwarzany ponownie. Co decyduje o powrocie i jak to naprawić?',
             max_tokens=950,
             evaluator=must_have([
                 ['widocznośc', 'widocznosc', 'visibilitytimeout', 'visibility'],
                 ['timeout', 'limit czasu'],
                 ['idempotent', 'duplikat', 'dwa razy'],
                 ['przedłuż', 'przedluz', 'renew', 'odśwież', 'odswiez', 'dłuższy', 'dluzszy', 'powyżej maksymalnego', 'powyzej maksymalnego'],
             ]),
             solution='Za powrót odpowiada VISIBILITYTIMEOUT: po odebraniu komunikat jest ukryty tylko na zadany czas, a jeśli konsument nie usunie go wcześniej, kolejka udostępni go ponownie. Gdy zadanie trwa dłużej niż TIMEOUT, komunikat wraca w trakcie pracy. Naprawa: ustawić limit dłuższy niż najdłuższe przetwarzanie albo PRZEDŁUŻAĆ widoczność w trakcie pracy (odnawianie). Niezależnie od tego funkcja musi być IDEMPOTENTNA, bo kolejki gwarantują co najmniej jedno dostarczenie — DUPLIKAT jest normalnym zdarzeniem. Warto też kierować powtarzające się błędy do kolejki trującej, zamiast pozwalać na nieskończone ponowienia.',
             expect="""Za powrót odpowiada VISIBILITYTIMEOUT: po odebraniu komunikat jest ukryty tylko na zadany czas, a jeśli konsument nie usunie go wcześniej, kolejka udostępni go ponownie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: idempotent, duplikat, dwa razy, przedłuż, przedluz, renew, odśwież, odswiez, dłuższy, dluzszy, powyżej maksymalnego, powyzej maksymalnego.""")
]


def fill() -> None:
    register(_T)
