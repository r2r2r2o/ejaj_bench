# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=c-u-wskaznik-na-zmienna-lokalna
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
"""c-u-wskaznik-na-zmienna-lokalna — C: wskaźnik na zmienną lokalną, który „działa” (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="c-u-wskaznik-na-zmienna-lokalna", domain="c",
             level=6,
             title="C: wskaźnik na zmienną lokalną, który „działa” (U)",
             prompt=(
                 "Funkcja `int *f(void) { int x = 42; return &x; }` zwraca adres zmiennej "
                 "lokalnej. Program ją woła, wypisuje wartość i NAJCZĘŚCIEJ dostaje 42. "
                 "Po dodaniu drugiego wywołania funkcji wypisuje śmieci. Kompilator bez "
                 "-Wall milczy. Wyjaśnij, dlaczego wartość bywa poprawna i dlaczego to nie "
                 "znaczy, że kod jest poprawny."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["stos", "stosu", "ramk", "ramkę", "ramke", "stack"],
                 ["nieważn", "niewazn", "wisząc", "wiszący", "wiszacy", "dangling", "nie istnieje",
                  "po powrocie"],
                 ["przypad", "przypadk", "zbieg okolicznoś", "zbieg okolicznos", "niezdefiniowan",
                  "undefined"],
                 ["nadpisz", "nadpis", "nadpisa", "kolejne wywołanie", "kolejnego wywołania",
                  "zostanie użyte"],
                 ["static", "globaln", "global", "malloc", "alokacj", "przekaz wskaźnik"],
             ]),
             solution=(
                 "Zmienna lokalna żyje na STOSIE w RAMCE funkcji, która po POWROCIE jest "
                 "zwalniana — wskaźnik staje się WISZĄCY (dangling). Adres nadal wskazuje "
                 "miejsce w pamięci, które po prostu przestało być zarezerwowane dla tej "
                 "zmiennej. Wartość 42 widzisz dlatego, że nikt jeszcze tej pamięci nie "
                 "NADPISAŁ — to zbieg okoliczności, a nie gwarancja. Drugie wywołanie kładzie "
                 "na te same adresy nową ramkę i wtedy w tym miejscu leżą inne dane (albo "
                 "zapamiętany wskaźnik do miejsca zwolnionego), więc wypisujesz śmieci. "
                 "Formalnie jest to ZACHOWANIE NIEZDEFINIOWANE: kompilator może zrobić "
                 "cokolwiek, także zoptymalizować kod tak, że 42 nie pojawi się nigdy. "
                 "Kompilator bez `-Wall` milczy, bo składnia jest poprawna — to błąd semantyki, "
                 "a nie gramatyki. Poprawne rozwiązania: (1) `static int x = 42;` — czas życia "
                 "zmiennej przedłużony (uwaga: jeden egzemplarz, nie jest bezpieczny w "
                 "wątkach), (2) alokacja dynamiczna (`malloc`) i odpowiedzialność wołającego za "
                 "`free`, (3) najlepiej: wołający PRZEKAZUJE WSKAŹNIK do swojej zmiennej "
                 "(`void f(int *out)`), więc o czasie życia decyduje ten, kto zna kontekst. "
                 "Samo „u mnie działa” jest tu najgorszą możliwą informacją."
             ),
             expect="""Wskaźnik do zwolnionej ramki stosu: dangling, niezdefiniowane zachowanie; działa przypadkiem. static / malloc / przekazać wskaźnik.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nadpisz, nadpis, nadpisa, kolejne wywołanie, kolejnego wywołania, zostanie użyte.""")
]


def fill() -> None:
    register(_T)
