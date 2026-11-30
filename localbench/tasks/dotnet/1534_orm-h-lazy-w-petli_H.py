# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=orm-h-lazy-w-petli
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=bazy_orm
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
"""orm-h-lazy-w-petli — ORM: leniwe ładowanie w pętli (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='orm-h-lazy-w-petli', domain='orm', level=4, tags=["edge", "statyczna"],
             title='ORM: leniwe ładowanie w pętli (H)',
             prompt='Raport iterujący po 500 zamówieniach i odczytujący zamowienie.Klient.Nazwa działa minuty. Co się dzieje i jak to naprawić w dwóch różnych stylach?',
             max_tokens=900,
             evaluator=must_have([
                 ['n+1', 'n + 1', 'n plus jeden'],
                 ['zapytan', 'query', 'select'],
                 ['join', 'eager', 'fetch', 'include', 'strategi'],
                 ['projekcj', 'select new', 'tylko potrzebn', 'dto'],
             ]),
             solution='To klasyczny problem N+1: pierwsze zapytanie pobiera 500 zamówień, a każde odwołanie do Klienta wywołuje OSOBNE zapytanie — łącznie 501 rund do bazy. Leniwe ładowanie (lazy loading) nie wie o pętli, więc nie może zoptymalizować całości. Naprawa w stylu ORM: EAGER loading / Include (EF), joinedload (SQLAlchemy), JOIN FETCH (Hibernate) — jedno zapytanie z JOIN-em. Naprawa w stylu zapytań: PROJEKCJA — pobierz od razu select new { zamowienie.Id, zamowienie.Klient.Nazwa } (albo odpowiednik DTO), czyli tylko potrzebne kolumny w jednym zapytaniu. Projekcja jest zwykle lepsza: nie ładuje całych encji, nie tworzy setek obiektów w kontekście i nie grozi tożsamością obiektów. Diagnostyka: włącz logowanie SQL (EF: LogTo, Hibernate: show_sql) — 501 zapytań widać natychmiast.',
             expect='Problem N+1: 501 zapytań zamiast jednego. Naprawa: eager loading (Include/joinedload/JOIN FETCH) albo projekcja do DTO z jednym SELECT.')
]


def fill() -> None:
    register(_T)
