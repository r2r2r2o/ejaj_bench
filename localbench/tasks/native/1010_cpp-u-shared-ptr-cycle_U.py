# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cpp-u-shared-ptr-cycle
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""cpp-u-shared-ptr-cycle — C++: cykl w `shared_ptr` nie zwalnia pamięci (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='cpp-u-shared-ptr-cycle', domain='cpp',
             level=6,
             tags=[],
             title='C++: cykl w `shared_ptr` nie zwalnia pamięci (U)',
             prompt='Dwa obiekty trzymają się nawzajem przez `shared_ptr`. Po zniszczeniu „głównego” obiektu pamięć nie wraca, choć destruktory nie są wołane. Wyjaśnij mechanizm i wskaż poprawkę.',
             max_tokens=1100,
             evaluator=must_have([
                 ['cykl', 'obieg', 'pętla', 'petla'],
                 ['licznik', 'odwołań', 'odwolan', 'reference'],
                 ['wyciek', 'nie zwalnia', 'nie niszcz', 'nigdy nie'],
                 ['weak_ptr', 'weak', 'słab', 'slab'],
             ]),
             solution='Shared_ptr zwalnia obiekt, gdy LICZNIK ODWOŁAŃ (reference) spadnie do zera. W CYKLU (OBIEG, PĘTLA) dwa obiekty trzymają się nawzajem, więc licznik każdego z nich NIGDY NIE spada do zera: utrata zewnętrznego uchwytu („głównego” wskaźnika) NIE NISZCZY węzłów cyklu — pamięć NIE WRACA (WYCIEK), a węzły żyją dalej. Destruktory się nie wykonują, bo niszczenie jest właśnie konsekwencją zejścia licznika. Poprawka: skierować jedną stronę cyklu na WEAK_PTR (SŁABY wskaźnik), który nie zwiększa licznika i pozwala obiektowi zniknąć — drugi obiekt dowiaduje się o tym przez wygaśnięcie (expired/lock). Reguła projektowa: relacja „posiada” przez shared_ptr, a relacja „obserwuje” (albo wsteczna) przez weak_ptr. Jeśli cykl jest nieunikniony, można też przerwać go jawnie w destruktorze właściciela, póki węzły są osiągalne, lub przekazać właścicielstwo struktury bez cykli. Cykle w shared_ptr to jeden z najczęstszych wycieków w nowoczesnym C++.', expect="""Shared_ptr zwalnia obiekt, gdy LICZNIK ODWOŁAŃ (reference) spadnie do zera. W CYKLU (OBIEG, PĘTLA) dwa obiekty trzymają się nawzajem, więc licznik każdego z nich NIGDY NIE spada do zera: utrata zewnętrznego uchwytu („głównego” wskaźnika) NIE NISZCZY węzłów cyklu — pamięć NIE WRACA (WYCIEK), a węzły żyją dalej. Destruktory się nie wykonują, bo niszczenie jest właśnie konsekwencją zejścia licznika. Poprawka: skierować jedną stronę cyklu na WEAK_PTR (SŁABY wskaźnik), który nie zwiększa licznika i pozwala obiektowi zniknąć — drugi obiekt dowiaduje się o tym przez wygaśnięcie (expired/lock). Reguła projektowa: relacja „posiada” przez shared_ptr, a relacja „obserwuje” (albo wsteczna) przez weak_ptr. Jeśli cykl jest nieunikniony, można też przerwać go jawnie w destruktorze właściciela, póki węzły są osiągalne, lub przekazać właścicielstwo struktury bez cykli. Cykle w shared_ptr to jeden z najczęstszych wycieków w nowoczesnym C++.""")
]


def fill() -> None:
    register(_T)
