# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ef-h-asenumerable-przed-where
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""ef-h-asenumerable-przed-where — EF Core: AsEnumerable przed Where ściąga całą tabelę (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ef-h-asenumerable-przed-where", domain="entityframework",
             level=4, tags=["edge", "statyczna"],
             title="EF Core: AsEnumerable przed Where ściąga całą tabelę (H)",
             prompt=(
                 "Zapytanie EF Core:\n\n"
                 "```csharp\n"
                 "var wynik = db.Klienci.AsEnumerable().Where(k => k.Miasto == \"Kraków\").ToList();\n"
                 "```\n\n"
                 "Działa poprawnie, ale przy 2 mln wierszy trwa 40 sekund i zużywa 3 GB pamięci. "
                 "Wersja z `AsQueryable()` jest natychmiastowa. Wyjaśnij różnicę i wskaż, "
                 "co jeszcze może spowodować ten sam efekt."
             ),
             max_tokens=950,
             # F0408: AsEnumerable NIE buforuje — zmienia WIĄZANIE operatorów na
             # LINQ-to-Objects (strumień, nadal śledzony); buforuje dopiero ToList.
             evaluator=must_have([
                 ["ienumerable", "ienumerable", "klient", "w pamięci", "w pamieci"],
                 ["iqueryable", "iqueryable", "drzewo wyrażeń", "drzewo wyrazen", "expression tree"],
                 ["sql", "tłumacz", "tlumacz", "przetłumacz", "przetlumacz", "server"],
                 ["tolist", "materializ", "ściąga", "sciaga", "pobiera", "pobranie"],
                 ["asnotracking", "tostring", "selektor", "projekcj", "podzapytanie", "func<"],
                 ["nie materializuje", "nie buforuje", "nie buforują", "strumieniowo",
                  "strumieniowe", "streaming", "wiązanie operatorów", "wiazanie operatorow",
                  "zmienia wiązanie", "buforuje dopiero", "dopiero tolist"],
             ]),
             solution=(
                 "`AsEnumerable()` zmienia typ na IEnumerable i kończy tłumaczenie: dalej pracuje "
                 "LINQ to Objects, więc `Where` wykonuje się W PAMIĘCI, na obiektach już "
                 "pobieranych. EF Core nie ma jak zobaczyć lambdy, bo to zwykły delegat, a nie "
                 "DRZEWO WYRAŻEŃ — nie da się jej PRZETŁUMACZYĆ na SQL. Efekt: `SELECT * FROM "
                 "Klienci` bez żadnego filtra, a filtr działa na koniec. `AsQueryable()`/"
                 "`IQueryable` zachowuje drzewo wyrażeń, więc `Where` ląduje w klauzuli WHERE "
                 "i SERVER zwraca kilkaset wierszy — stąd natychmiastowy wynik. Ważne: "
                 "`AsEnumerable` samo NIE MATERIALIZUJE (nie buforuje) — zmienia WIĄZANIE "
                 "operatorów na LINQ-to-Objects, a dane płyną STRUMIENIOWO; buforuje dopiero "
                 "`ToList()`/`ToArray`. Śledzenie nadal działa (enumerowane encje trafiają do "
                 "trackera). Ten sam efekt (filtr w pamięci) wywołuje też `ToList()` w środku "
                 "łańcucha, iterowanie `foreach` w połowie zapytania, wywołanie metody C#-owej "
                 "w predykacie (nie do przetłumaczenia → wyjątek albo ciche przejście do "
                 "pamięci) oraz `SELECT`-owanie całych encji zamiast PROJEKCJI (`Select` tylko "
                 "potrzebnych pól). Do tego brak `AsNoTracking()` w odczycie dokłada narzut "
                 "change trackera. Reguła: filtr i projekcja przed końcem łańcucha; "
                 "`AsEnumerable` ma sens wyłącznie na samym końcu."
             ),
             expect="""AsEnumerable kończy tłumaczenie (filtr w pamięci); samo nie buforuje — zmienia wiązanie, strumień; buforuje ToList. Filtrować na IQueryable.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: asnotracking, tostring, selektor, projekcj, podzapytanie, func<.""")
]


def fill() -> None:
    register(_T)
