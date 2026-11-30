# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-h-past-perfect-vs-past
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""en-h-past-perfect-vs-past — Angielski: past perfect a zwykłe past (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='en-h-past-perfect-vs-past', domain='angielski', level=4, tags=["edge"],
             title='Angielski: past perfect a zwykłe past (H)',
             prompt='Uzupełnij: „When we ___ (arrive) at the cinema, the film ___ (already / start).” Wyjaśnij, dlaczego jeden czasownik wymaga innej formy niż drugi.',
             max_tokens=900,
             evaluator=must_have([
                 ['arrived'],
                 ['had already started', 'had already start', 'already started'],
                 ['wcześniej', 'wczesniej', 'przed', 'earlier', 'before'],
                 ['past perfect', 'zaprzeszł', 'zaprzeszl'],
             ]),
             solution='„When we ARRIVED at the cinema, the film HAD ALREADY STARTED.” Pierwszy czasownik w zwykłym past simple, bo podaje moment odniesienia. Drugi w PAST PERFECT (had + 3. forma), bo wydarzył się WCZEŚNIEJ niż ten moment — to „przeszłość w przeszłości”. Bez tej formy zdanie „the film already started” jest zrozumiałe, ale gubi informację o kolejności. Słowo „already” zwykle współwystępuje z past perfect, ale samo go nie wymusza — o formie decyduje KOLEJNOŚĆ zdarzeń. Uwaga: „when we had arrived” znaczyłoby „po tym, jak dotarliśmy”, czyli odwrotną kolejność.',
             expect='arrived / had already started — film zaczął się wcześniej niż przyjście, stąd past perfect (przeszłość w przeszłości).')
]


def fill() -> None:
    register(_T)
