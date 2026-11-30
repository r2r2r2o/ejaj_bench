# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ef-u-n-plus-jeden-projekcja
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
"""ef-u-n-plus-jeden-projekcja — EF Core: N+1 ukryte w rzutowaniu (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ef-u-n-plus-jeden-projekcja", domain="entityframework", level=6,
             tags=["statyczna"],
             title="EF Core: N+1 ukryte w rzutowaniu (U)",
             prompt=(
                 "Na EF Core 3.x zapytanie `var x = db.Autory.Select(a => new { a.Nazwa, Ksiazki = "
                 "a.Ksiazki.ToList() })` wykonuje jedno zapytanie na autorów i dodatkowo jedno na "
                 "każdego autora. Zamiana na `.Include(a => a.Ksiazki)` też nie zawsze wystarcza. Wyjaśnij, "
                 "dlaczego rzutowanie na typ anonimowy psuje wczytywanie powiązanych danych, "
                 "czym różni się `Include` od projekcji, czy to zachowanie zależy od wersji, "
                 "i co zrobić, gdy tabela ma tysiące autorów po kilka tysięcy książek."
             ),
             max_tokens=1000,
             # F0405: zachowanie zależy od wersji — na EF Core 3.x klient + N+1,
             # od EF Core 5 zwykle jeden LEFT JOIN (wtedy grozi kartezjan, nie N+1).
             evaluator=must_have([
                 ["n+1", "n + 1", "zapytanie na każd", "zapytania na każd", "osobne zapytani"],
                 ["ignorowan", "jest ignorowane", "nie działa", "nie dziala", "gubi",
                  "nie ma encj", "tylko dla encj"],
                 ["asSplitQuery", "split quer", "splitquery", "rozdziel", "kilka zapytań",
                  "kilka zapytan"],
                 ["asnotracking", "no tracking", "bez śledzen", "bez sledzen"],
                 ["paginac", "stronicow", "kartezjań", "kartezjan", "duplikat", "pamięc", "pamiec"],
                 ["ef core 5", "efcore 5", "od wersji 5", "wersji 5", "wersja 5", "ef core 3",
                  "wersji 3", "zależy od wersji", "zalezy od wersji", "left join",
                  "wygenerowany sql", "wygenerowane sql", "sprawdź sql", "sprawdz sql"],
             ]),
             solution=(
                 "Zachowanie zależy od WERSJI (i providera) — rozstrzyga wygenerowany SQL. Na "
                 "EF Core 3.x `a.Ksiazki.ToList()` w `Select` nie tłumaczy się na SQL: EF wykonuje "
                 "zapytanie główne, a potem dla KAŻDEGO autora osobne zapytanie o książki — "
                 "klasyczny problem N+1 (ewaluacja po stronie klienta). Od EF Core 5 ten sam "
                 "kształt zwykle tłumaczy się na JEDNO zapytanie z LEFT JOIN (SQL Server) — wtedy "
                 "grozi efekt KARTEZJAŃSKI i duplikaty, nie N+1. Niezależnie od wersji `Include` "
                 "(EAGER loading) działa tylko wtedy, gdy zapytanie ZWRACA encje; przy "
                 "RZUTOWANIU/PROJEKCJI `Include` jest IGNOROWANE, bo nie ma już encji, do której "
                 "można dołączyć. Zamiast tego: projekcja, ale czysto SQL-owa (`Select(a => new "
                 "{ a.Nazwa, Ksiazki = a.Ksiazki.Select(k => k.Tytul) })`), albo `Include` + "
                 "rzutowanie po stronie klienta. Przy tysiącach autorów stosujemy "
                 "`AsSplitQuery()` — kilka ROZDZIELONYCH zapytań — oraz `AsNoTracking()` "
                 "(bez ŚLEDZENIA encji, mniej pamięci) i PAGINACJĘ/STRONICOWANIE, żeby nie "
                 "wciągać całości do pamięci."
             ),
             expect="N+1 na EF Core 3.x (klient); od EF 5 zwykle jeden LEFT JOIN (kartezjan); "
                    "Include tylko dla encji; projekcja SQL-owa, AsSplitQuery, AsNoTracking, paginacja.")
]


def fill() -> None:
    register(_T)
