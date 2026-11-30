# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logo-v-repcount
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
"""logo-v-repcount — Logo: repcount a licznik pętli (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='logo-v-repcount', domain='logo',
             level=5,
             tags=[],
             title='Logo: repcount a licznik pętli (V)',
             prompt='W pętli powtórzenia żółw ma rysować odcinki o długości równej numerowi powtórzenia, ale rysuje zawsze ten sam. Co jest nie tak i jak to poprawić?',
             max_tokens=950,
             evaluator=must_have([
                 ['repcount', 'repcouncie', 'licznik'],
                 ['repeat'],
                 ['stał', 'stala', 'tej samej', 'nie zmienia'],
                 ['razy', 'mnoż', 'mnoz', '*', 'pomnoż', 'pomnoz'],
             ]),
             solution='W Logo numer bieżącego powtórzenia jest dostępny przez REPCOUNT i zwiększa się w każdej iteracji. Jeśli długość odcinka wychodzi zawsze taka sama, to znaczy, że ktoś użył STAŁEJ liczby zamiast repcount — albo wpisał wartość poza pętlą, przez co nie zmienia się przy kolejnych obrotach. Poprawnie: wewnątrz repeat wykonuj forward (RAZY * repcount) albo forward repcount, jeśli długość ma wynosić dokładnie tyle, ile numer powtórzenia. Wartość trzeba liczyć W ŚRODKU pętli, bo dopiero tam repcount ma właściwą wartość. Typowy błąd początkujących: policzenie długości raz przed repeat i użycie jej w całej pętli.',
             expect="""W Logo numer bieżącego powtórzenia jest dostępny przez REPCOUNT i zwiększa się w każdej iteracji.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: repeat, stał, stala, tej samej, nie zmienia, razy, mnoż, mnoz, *, pomnoż, pomnoz.""")
]


def fill() -> None:
    register(_T)
