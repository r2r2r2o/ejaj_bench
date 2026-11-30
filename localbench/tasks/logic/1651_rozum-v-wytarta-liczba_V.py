# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rozum-v-wytarta-liczba
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""rozum-v-wytarta-liczba — Rozumowanie: wytarta liczba z tablicy (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='rozum-v-wytarta-liczba', domain='rozumowanie',
             level=5,
             tags=[],
             title='Rozumowanie: wytarta liczba z tablicy (V)',
             prompt='Na tablicy wypisano liczby od 1 do 100, po czym jedną liczbę wytarto. Suma pozostałych wynosi 5047. Którą liczbę wytarto i jak to policzyć?',
             max_tokens=950,
             evaluator=must_have([
                 ['5050'],
                 ['5050 - 5047', '5050 − 5047', 'wynosi 3', 'daje 3', 'równe 3', 'rowne 3'],
                 ['odejm', 'różnic', 'roznica', 'różnica'],
                 ['trzy', 'liczba 3', 'była to 3', 'byla to 3'],
             ]),
             solution='Suma liczb od 1 do 100 to 5050 — ze wzoru n(n+1)/2 dla n = 100. Skoro po wytarciu zostało 5047, to brakująca liczba wynosi 5050 - 5047 = 3. Metoda działa, bo suma całości jest znana z góry: wystarczy ODEJMOWAĆ sumę reszty od sumy pełnej, a nie zgadywać. Odpowiedź: wytarto liczbę trzy. Uwaga na wariant trudniejszy: gdyby suma reszty była większa od 5050, założenie byłoby sprzeczne i trzeba by sprawdzić, czy na tablicy na pewno były liczby 1–100.',
             expect='Odpowiedź: wytarto liczbę 3 — 5050 - 5047 = 3 (odejmowanie).')
]


def fill() -> None:
    register(_T)
