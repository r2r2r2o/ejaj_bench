# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nhibernate-u-sesja-a-watki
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
"""nhibernate-u-sesja-a-watki — NHibernate: sesja współdzielona między wątkami (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='nhibernate-u-sesja-a-watki', domain='nhibernate',
             level=6,
             tags=['statyczna'],
             title='NHibernate: sesja współdzielona między wątkami (U)',
             prompt='Aplikacja używa jednej sesji na cały proces i pod obciążeniem zwraca dane z niewłaściwych żądania. Jak działa sesja i jak ją poprawnie zorganizować?',
             max_tokens=1100,
             evaluator=must_have([
                 ['sesja nie jest', 'nie jest bezpieczn', 'nie jest watko', 'not thread-safe', 'wątkowo'],
                 ['na żądanie', 'na zadanie', 'per request', 'na wątek', 'na watku'],
                 ['cache', 'pamięci podręcznej', 'pamieci podrecznej', 'identity map', 'bufor'],
                 ['zamkn', 'usun', 'dispose', 'sprząt', 'sprzat', 'zwoln'],
             ]),
             solution='SESJA nie jest wątkowo bezpieczna: trzyma wewnętrzny CACHE (mapę tożsamości) i stan jednostek, więc współdzielona między WĄTKAMI zwraca dane z innych żądań i psuje śledzenie zmian. Poprawnie: jedna sesja na ŻĄDANIE (albo na jednostkę pracy), otwierana i zamykana w tym samym wątku, najlepiej w transakcji obejmującej całą operację. Po zakończeniu sesję trzeba ZAMKNĄĆ i zwolnić, żeby CACHE nie rósł, a połączenie wróciło do puli. Kontekst wątku (np. kontekst żądania) jest dobrym miejscem na trzymanie sesji, ale nie pole statyczne ani singleton. Zasada: sesja to jednostka pracy, nie globalny obiekt aplikacji.', expect="""SESJA nie jest wątkowo bezpieczna: trzyma wewnętrzny CACHE (mapę tożsamości) i stan jednostek, więc współdzielona między WĄTKAMI zwraca dane z innych żądań i psuje śledzenie zmian. Poprawnie: jedna sesja na ŻĄDANIE (albo na jednostkę pracy), otwierana i zamykana w tym samym wątku, najlepiej w transakcji obejmującej całą operację. Po zakończeniu sesję trzeba ZAMKNĄĆ i zwolnić, żeby CACHE nie rósł, a połączenie wróciło do puli. Kontekst wątku (np. kontekst żądania) jest dobrym miejscem na trzymanie sesji, ale nie pole statyczne ani singleton. Zasada: sesja to jednostka pracy, nie globalny obiekt aplikacji.""")
]


def fill() -> None:
    register(_T)
