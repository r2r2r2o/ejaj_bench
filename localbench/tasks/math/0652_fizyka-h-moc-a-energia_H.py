# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fizyka-h-moc-a-energia
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""fizyka-h-moc-a-energia — Fizyka: moc a energia (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='fizyka-h-moc-a-energia', domain='fizyka', level=4, tags=["edge"],
             title='Fizyka: moc a energia (H)',
             prompt='Dwa silniki wykonują tę samą pracę: pierwszy w 2 s, drugi w 10 s. Który ma większą moc i ile razy? Co można powiedzieć o wykonanej pracy?',
             max_tokens=900,
             evaluator=must_have([
                 ['pięć razy', 'piec razy', '5 razy', 'pięciokrotnie', 'pieciokrotnie'],
                 ['pierwszy silnik', 'silnik pierwszy', 'pierwszy ma'],
                 ['praca jest ta sama', 'ta sama praca', 'ta sama (to założenie', 'to założenie zadania'],
                 ['dżul', 'dzul', 'wat', 'praca przez czas', 'praca / czas'],
             ]),
             solution='Praca jest TA SAMA (to założenie zadania), a moc to praca przez czas (P = W/t). Pierwszy silnik: W/2, drugi: W/10 — PIERWSZY ma więc PIĘĆ RAZY większą moc (10/2 = 5). Jednostki: praca w DŻULACH, moc w WATACH (1 W = 1 J/s). Pułapka potoczna: „mocniejszy silnik wykona więcej pracy” — nie, mocniejszy wykona tę samą pracę SZYBCIEJ. Drugą stroną jest sprawność: silnik o większej mocy nie musi być sprawniejszy — moc mówi o tempie, sprawność o stratach.',
             expect='Pierwszy ma 5 razy większą moc (P = W/t); praca jest ta sama. Moc mówi o tempie, nie o ilości pracy.')
]


def fill() -> None:
    register(_T)
