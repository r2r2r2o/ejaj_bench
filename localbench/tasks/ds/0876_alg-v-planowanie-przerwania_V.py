# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=alg-v-planowanie-przerwania
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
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
"""alg-v-planowanie-przerwania — Algorytmy: najwięcej zadań bez kolizji

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="alg-v-planowanie-przerwania", domain="algorytmy", level=5,
             tags=["statyczna"],
             title="Algorytmy: najwięcej zadań bez kolizji",
             prompt=(
                 "Masz listę zadań z dwoma znacznikami czasu; trzeba wybrać jak najwięcej zadań, "
                 "które się nie nakładają. Wyjaśnij, po jakim kryterium sortować i dlaczego dwa "
                 "inne naturalne kryteria zawodzą."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["zakończen", "zakonczen", "końca", "konca", "finish"],
                 ["rosnąco", "rosnaco", "po zakończeniu", "po zakonczeniu", "finish"],
                 ["najkrótsz", "najkrotsz", "czas trwania", "długości", "dlugosci"],
                 ["najwcześniej zaczyna", "najwczesniej zaczyna", "startu", "rozpoczęcia"],
                 ["kontrprzykład", "kontrprzyklad", "gorszy", "nie optymaln", "zawodzi"],
             ]),
             solution=(
                 "Sortujemy ROSNĄCO po CZASIE ZAKOŃCZENIA i bierzemy zachłannie każde zadanie, "
                 "które STARTUje nie wcześniej niż koniec poprzedniego. Kryterium NAJKRÓTSZY CZAS "
                 "TRWANIA zawodzi, bo krótkie zadanie może blokować kilka dłuższych; kryterium "
                 "NAJWCZEŚNIEJSZY START też zawodzi — wcześnie zaczęte zadanie potrafi zajmować "
                 "cały horyzont. Kontrprzykłady pokazują, że tylko kolejność po zakończeniu daje "
                 "optimum."
             ),
             expect="""Sortowanie po czasie zakończenia; start i czas trwania dają gorszy wynik.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: rosnąco, rosnaco, po zakończeniu, po zakonczeniu, finish, najwcześniej zaczyna, najwczesniej zaczyna, startu, rozpoczęcia.""")
]


def fill() -> None:
    register(_T)
