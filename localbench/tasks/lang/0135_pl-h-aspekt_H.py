# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-h-aspekt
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""pl-h-aspekt — Polski: aspekt a czas teraźniejszy (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pl-h-aspekt", domain="polski", level=4, tags=["edge", "statyczna"],
             title="Polski: aspekt a czas teraźniejszy (hard)",
             prompt=(
                 "Trzy formy: (1) „Piszę list.” (2) „Napiszę list.” (3) „Napisam list.”\n"
                 "Jedna jest niepoprawna. Wskaż którą, wyjaśnij mechanizm gramatyczny "
                 "i podaj, jak powiedzieć, że czynność trwa w tej chwili, a jak, że jest już zakończona."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["trzecie", "(3)"],
                 ["dokonan", "niedokonan"],
                 ["nie mają formy", "nie maja formy", "nie mają czasu", "nie maja czasu", "nie tworzą", "nie tworza"],
                 ["przyszł", "przyszly", "przeszł", "przeszl"],
             ]),
             solution=(
                 'Niepoprawne jest (3) „Napisam list.” — czasowniki DOKONANE nie mają '
                 'formy czasu teraźniejszego, bo dokonana czynność jest z natury '
                 'zakończona i nie może dziać się „teraz”. Aspekt dokonany ma tylko czas '
                 'przyszły („napiszę”) i przeszły („napisałem”). Czynność trwającą '
                 'w tej chwili wyraża czas teraźniejszy czasownika NIEDOKONANEGO („piszę”), '
                 'a zakończoną czas przeszły czasownika dokonanego („już napisałem”).'
             ),
             expect="""(3) błędne — aspekt dokonany nie ma czasu teraźniejszego.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nie mają formy, nie maja formy, nie mają czasu, nie maja czasu, nie tworzą, nie tworza, przyszł, przyszly, przeszł, przeszl.""")
]


def fill() -> None:
    register(_T)
