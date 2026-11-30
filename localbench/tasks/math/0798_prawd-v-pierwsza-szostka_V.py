# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prawd-v-pierwsza-szostka
# verifier_kind=rubric_judge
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
"""prawd-v-pierwsza-szostka — Prawdopodobieństwo: ile rzutów do pierwszej szóstki (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='prawd-v-pierwsza-szostka', domain='prawdopodobienstwo',
             level=5,
             tags=[],
             title='Prawdopodobieństwo: ile rzutów do pierwszej szóstki (V)',
             prompt='Rzucamy kostką aż wypadnie six. Ile rzutów wykonamy średnio i jakie jest prawdopodobieństwo, że potrzeba więcej niż trzy?',
             max_tokens=950,
             evaluator=must_have([
                 ['6', 'sześć', 'szesc'],
                 ['1/6', 'jedna szósta', 'jedna szosta', 'p = 1'],
                 ['(5/6)', '5/6', 'geometryczn', 'geometryczn'],
                 ['216', '125/216', '0,58', '58'],
             ]),
             solution='Rozkład liczby prób do pierwszego sukcesu jest GEOMETRYCZNY z p = 1/6, więc oczekiwana liczba rzutów to 1/p = 6 — średnio sześć. Prawdopodobieństwo, że potrzeba WIĘCEJ niż trzy rzuty, to prawdopodobieństwo trzech porażek z rzędu: (5/6)^3 = 125/216 ≈ 0,579, czyli około 58%. Warto zauważyć, że mediana jest mniejsza od średniej (4 rzuty): rozkład geometryczny jest silnie skośny, bo długie serie porażek ciągną średnią w górę. To wyjaśnia, dlaczego „średnio sześć” nie znaczy „zwykle sześć”.',
             expect="""Rozkład liczby prób do pierwszego sukcesu jest GEOMETRYCZNY z p = 1/6, więc oczekiwana liczba rzutów to 1/p = 6 — średnio sześć.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: 216, 125/216, 0,58, 58.""")
]


def fill() -> None:
    register(_T)
