# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rest-v-429-retry-after
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""rest-v-429-retry-after — REST: klient ignoruje nagłówek ponowień (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='rest-v-429-retry-after', domain='rest',
             level=5,
             tags=[],
             title='REST: klient ignoruje nagłówek ponowień (V)',
             prompt='Usługa zwraca kod 429 z informacją, po jakim czasie można ponowić, ale klient ponawia natychmiast i ruch rośnie. Jak zaprojektować poprawne ponawianie?',
             max_tokens=950,
             evaluator=must_have([
                 ['too many requests', 'limit zapytań', 'limit zapytan', 'przeciążonej'],
                 ['retry-after', 'retry after'],
                 ['wykładnicz', 'wykladnicz', 'backoff', 'losow', 'jitter', 'opóźnien', 'opoznien'],
                 ['honorow', 'respekt', 'uwzględni', 'uwzgledni', 'posłuch', 'posluch', 'zastosuj'],
             ]),
             solution='Kod 429 (Too Many Requests) i nagłówek RETRY-AFTER mówią wprost, kiedy wolno ponowić. Klient, który ponawia NATYCHMIAST, dokłada ruch do już przeciążonej usługi — klasyczna pętla pogorszenia. Poprawnie: HONOROWAĆ RETRY-AFTER (odczekać podany czas, a nie własny), a gdy nagłówka nie ma — użyć WYKŁADNICZEGO opóźnienia z LOSOWYM rozrzutem (backoff + jitter), żeby wszyscy klienci nie uderzyli jednocześnie. Trzeba też ograniczyć liczbę prób i po wyczerpaniu zgłosić błąd, a nie próbować w nieskończoność. Ponawianie ma sens tylko dla błędów przejściowych — 429, 503, timeouts; przy 400 czy 401 ponowienie nic nie zmieni.',
             expect="""Kod 429 (Too Many Requests) i nagłówek RETRY-AFTER mówią wprost, kiedy wolno ponowić.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wykładnicz, wykladnicz, backoff, losow, jitter, opóźnien, opoznien, honorow, respekt, uwzględni, uwzgledni, posłuch, posluch, zastosuj.""")
]


def fill() -> None:
    register(_T)
