# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=c-h-sizeof-tablicy-w-funkcji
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
"""c-h-sizeof-tablicy-w-funkcji — C: sizeof tablicy wewnątrz funkcji (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="c-h-sizeof-tablicy-w-funkcji", domain="c",
             level=4, tags=["edge"],
             title="C: sizeof tablicy wewnątrz funkcji (H)",
             prompt=(
                 "Program liczy liczbę elementów tablicy przez `sizeof(tab) / sizeof(tab[0])` "
                 "w funkcji `main` i dostaje 10. Ta sama linia przeniesiona do funkcji "
                 "`void f(int tab[])` daje 2. Na starszym kompilatorze przechodziło to przy "
                 "`-Wall` bez ostrzeżeń. Wyjaśnij wynik i podaj dwa poprawne sposoby "
                 "przekazania rozmiaru."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["wskaźnik", "wskaznik", "pointer"],
                 ["rozmiar wskaźnika", "rozmiar wskaznika", "8 bajt", "4 bajt", "sizeof(int *)",
                  "sizeof(int*)"],
                 ["argument", "parametr"],
                 ["sizeof", "rozmiar"],
                 ["makro", "#define", "rozmiar_tab", "sizeof(tab) / sizeof(tab[0])", "const size_t"],
                 # F0422: nowe GCC ostrzegają (-Wsizeof-array-argument w -Wall) —
                 # samo „ostrzega" by łapało też starą tezę „nie ostrzega",
                 # więc grupa wymaga nazwy diagnostyki albo zakresu (nowe GCC).
                 ["-wsizeof", "sizeof-array", "ostrzegają", "ostrzegaja",
                  "ostrzega, że", "ostrzega, ze", "nowe gcc", "nowy gcc",
                  "nowe kompilator", "nowsz", "gcc 1", "część -wall", "czesc -wall"],
             ]),
             solution=(
                 "W C tablica jako ARGUMENT funkcji ulega rozpadowi na WSKAŹNIK: `void f(int tab[])` "
                 "znaczy dokładnie `void f(int *tab)`. Wewnątrz funkcji `sizeof(tab)` daje więc "
                 "ROZMIAR WSKAŹNIKA (na maszynie 64-bitowej 8 bajtów, na 32-bitowej 4), a nie "
                 "rozmiar tablicy. Dla `int` na 64 bitach: 8 / 4 = 2 — i stąd wynik 2, niezależny "
                 "od tego, ile elementów naprawdę przekazano. W `main` tablica jest jeszcze "
                 "prawdziwą tablicą, więc `sizeof` zwraca 40 bajtów i wychodzi 10. Starsze "
                 "kompilatory nie ostrzegały przy `-Wall`, bo ten kod jest formalnie poprawny "
                 "— wyrażenie ma po prostu inny sens niż autor myślał; nowe GCC OSTRZEGAJĄ "
                 "(`-Wsizeof-array-argument`, część `-Wall`) wprost, że `sizeof` na parametrze "
                 "zwraca rozmiar wskaźnika. Poprawne rozwiązania: (1) przekazać "
                 "rozmiar osobnym PARAMETREM `size_t n` — najbardziej jawne, (2) zdefiniować "
                 "MAKRO `#define ROZMIAR_TAB(t) (sizeof(t) / sizeof((t)[0]))` i używać go TYLKO "
                 "w miejscu, gdzie tablica jest jeszcze tablicą, (3) opakować tablicę w strukturę "
                 "`struct { int dane[10]; }`, bo struktura przekazywana przez wskaźnik nadal zna "
                 "swój rozmiar. Częsty błąd wariantowy: `sizeof` w funkcji przyjmującej "
                 "`int tab[10]` — 10 w nawiasach nic nie znaczy, to komentarz."
             ),
             expect="""Tablica rozpada się na wskaźnik; sizeof daje rozmiar wskaźnika. Przekazać rozmiar parametrem lub makrem.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: makro, #define, rozmiar_tab, sizeof(tab) / sizeof(tab[0]), const size_t, -wsizeof, sizeof-array, ostrzegają, ostrzegaja, ostrzega, że, ostrzega, ze, nowe gcc, nowy gcc, nowe kompilator, nowsz, gcc 1, część -wall, czesc -wall.""")
]


def fill() -> None:
    register(_T)
