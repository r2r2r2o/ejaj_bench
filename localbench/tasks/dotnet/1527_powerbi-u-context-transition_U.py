# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=powerbi-u-context-transition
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""powerbi-u-context-transition — Power BI: przejście kontekstu wiersza (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key='powerbi-u-context-transition', domain='powerbi',
             level=6,
             tags=['statyczna'],
             title='Power BI: przejście kontekstu wiersza (U)',
             prompt='Miara używa kolumny tej samej tabeli w funkcji agregującej i zwraca sumę całej tabeli, a nie wartość dla wiersza. Co dzieje się z kontekstem i jak to poprawić?',
             max_tokens=1100,
             # F0526: prompt mówi o MIARZE — w mierze nie ma kontekstu wiersza,
             # więc agregat bez grupowania bierze całą tabelę. Miara modelu
             # użyta w wierszu przechodzi automatycznie (nie zawsze jawnie).
             evaluator=reject_specific_claim(must_have([
                 ['kontekst wiersza', 'kontekst wierszy', 'row context', 'kontekście wiersza'],
                 ['kontekście filtra', 'kontekscie filtra', 'kontekst filtru', 'funkcje agregujące'],
                 ['calculate', 'calculate('],
                 ['automatycznie', 'automatic', 'sama przenosi', 'samo przenosi', 'miara modelu'],
             ]), ['zawsze jawnie', 'zawsze trzeba przejść', 'zawsze potrzebny calculate',
                   'zawsze opakować', 'zawsze recznie']),
             solution='MIARA liczy w KONTEKŚCIE FILTRA i nie ma kontekstu wiersza: bez grupowania w wizualizacji agregat widzi całą tabelę, więc każdy wiersz pokazuje tę samą sumę. Poprawka: dodać grupowanie albo zawęzić filtr w formule. Gdy kontekst wiersza ISTNIEJE (kolumna obliczana, iterator), goła agregacja też liczy „obok” wiersza — wtedy PRZEJŚCIE robi jawny CALCULATE. Ale użycie MIARY MODELU w kontekście wiersza przechodzi AUTOMATYCZNIE: miara sama przenosi wiersz w filtr. Odwrotny problem: w miarach odwołanie do kolumny bez agregacji daje błąd, bo wiersza nie ma.', expect="""MIARA liczy w KONTEKŚCIE FILTRA i nie ma kontekstu wiersza: bez grupowania w wizualizacji agregat widzi całą tabelę, więc każdy wiersz pokazuje tę samą sumę. Poprawka: dodać grupowanie albo zawęzić filtr w formule. Gdy kontekst wiersza ISTNIEJE (kolumna obliczana, iterator), goła agregacja też liczy „obok” wiersza — wtedy PRZEJŚCIE robi jawny CALCULATE. Ale użycie MIARY MODELU w kontekście wiersza przechodzi AUTOMATYCZNIE: miara sama przenosi wiersz w filtr. Odwrotny problem: w miarach odwołanie do kolumny bez agregacji daje błąd, bo wiersza nie ma.""")
]


def fill() -> None:
    register(_T)
