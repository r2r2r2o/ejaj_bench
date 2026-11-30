# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nhibernate-h-sesja-a-lazy
# verifier_kind=consistency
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""nhibernate-h-sesja-a-lazy — NHibernate: sesja a leniwe ładowanie (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='nhibernate-h-sesja-a-lazy', domain='nhibernate', level=4, tags=["edge", "statyczna"],
             title='NHibernate: sesja a leniwe ładowanie (H)',
             prompt='Po zamknięciu sesji odczyt właściwości nawigacyjnej rzuca LazyInitializationException. Jakie są przyczyny i jak to rozwiązać bez wyłączania leniwości globalnie?',
             max_tokens=900,
             evaluator=must_have([
                 ['lazyinitializationexception', 'wymaga otwartej sesji', 'otwartej transakcji'],
                 ['zostały już zamknięte', 'zostały juz zamkniete'],
                 ['hibernate.initialize', 'pobierz dane eager', 'eager w miejscu'],
                 ['dto', 'projekcj', 'select new', 'transakcj'],
             ]),
             solution='Leniwe ładowanie wymaga OTWARTEJ sesji: kolekcja jest ładowana dopiero przy pierwszym odwołaniu, a jeśli sesja (i transakcja) zostały już zamknięte, NHibernate nie ma jak wysłać zapytania — stąd LazyInitializationException. Rozwiązania bez globalnego wyłączania leniwości: (1) pobierz dane EAGER w miejscu, gdzie sesja jest otwarta — `Fetch`/`Join` w zapytaniu albo `Hibernate.Initialize(kolekcja)`; (2) użyj PROJEKCJI do DTO (`Select new`) — wtedy pobierasz dokładnie potrzebne kolumny i żadna kolekcja nie musi być ładowana; (3) obejmij pracę TRANSKAKCJĄ (wzorzec „sesja na żądanie” z transakcją wokół całej operacji) i zwracaj DTO, nie encje. Antywzorce: wyłączanie leniwości globalnie (spowalnia wszystko i ładuje niepotrzebne dane) oraz `OpenSession` na czas wyświetlania widoku (trzyma połączenie i ukrywa problem N+1).',
             expect='Leniwe ładowanie potrzebuje OTWARTEJ sesji; po jej zamknięciu nie ma jak dociągnąć kolekcji. Rozwiązania: Fetch/Join lub Hibernate.Initialize, projekcja do DTO, transakcja obejmująca operację.')
]


def fill() -> None:
    register(_T)
