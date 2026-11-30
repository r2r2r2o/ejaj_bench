# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ef-h-zmiana-sledzenia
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
"""ef-h-zmiana-sledzenia — EF Core: encja poza kontekstem a Update (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='ef-h-zmiana-sledzenia', domain='entityframework', level=4, tags=["edge", "statyczna"],
             title='EF Core: encja poza kontekstem a Update (H)',
             prompt='Encja wczytana w innym kontekście i przekazana do Update nadpisuje wszystkie kolumny, także te niezmienione. Jak temu zapobiec?',
             max_tokens=900,
             evaluator=must_have([
                 ['db set.update', 'db_set_update', 'oznacza całą encję', 'oznacza cala encje', 'lost update'],
                 ['sledz', 'śledz', 'track'],
                 ['attach', 'stan', 'modified', 'unchanged'],
                 ['ismodified', 'konkretn', 'wlasciwosci', 'właściwości', 'entry('],
             ]),
             solution='DbSet.Update oznacza CAŁĄ encję jako Modified (albo dodaje, jeśli nie ma klucza), więc UPDATE obejmuje WSZYSTKIE kolumny — także te, których nikt nie zmienił. Jeśli encja pochodzi z innego kontekstu (albo z żądania HTTP), jej wartości mogą być nieaktualne i NADPISZĄ cudze zmiany (klasyczny „lost update”). Rozwiązania: (1) wczytaj encję w TYM kontekście i zmień tylko potrzebne właściwości — EF wyśle UPDATE tylko zmienionych kolumn; (2) Attach + jawne ustawienie stanu: entry.Property(x => x.Nazwa).IsModified = true, reszta zostaje Unchanged; (3) przy współbieżności dodaj token współbieżności ([Timestamp]/rowversion) — UPDATE z warunkiem na wersję zgłosi konflikt zamiast nadpisać. Uwaga na AsNoTracking przy odczycie: encja nie jest śledzona, więc późniejszy Update na niej to właśnie ten przypadek.',
             expect="""Update oznacza CAŁĄ encję jako Modified i nadpisuje wszystkie kolumny (lost update). Rozwiązanie: wczytaj w kontekście i zmień właściwości, albo Attach + IsModified na wybranych, plus token współbieżności.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: sledz, śledz, track.""")
]


def fill() -> None:
    register(_T)
