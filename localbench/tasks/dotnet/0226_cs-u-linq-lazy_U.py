# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-u-linq-lazy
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""cs-u-linq-lazy — C#: LINQ, odroczone wykonanie i wielokrotne wyliczenie (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="cs-u-linq-lazy", domain="csharp", level=6, tags=["statyczna"],
             title="C#: LINQ, odroczone wykonanie i wielokrotne wyliczenie (ultra hard)",
             prompt=(
                 "LINQ-to-Objects na `List<T>` o N elementach: `var q = list.Where(x => x > 5); "
                 "int a = q.Count(); int b = q.Count();`, a między wywołaniami dopisano jeden element.\n"
                 "a) Ile WYWOLAN predykatu (osobno: ile wyliczeń zapytania)?\n"
                 "b) Dlaczego `a` i `b` mogą się różnić?\n"
                 "c) Co zmienia `ToList()`?\n"
                 "d) Jak wykryć taki problem w kodzie produkcyjnym?"
             ),
             max_tokens=800,
             # F0512: predykat liczy się NA ELEMENT (N+(N+1)), nie „dwa razy".
             evaluator=reject_specific_claim(must_have([
                 ["odroczon", "deferred", "leniw"],
                 ["każdy element", "kazdy element", "na element", "per element",
                  "n + (n + 1)", "n+(n+1)", "2n + 1", "2n+1"],
                 ["dwa wyliczenia", "dwukrotn", "dwa razy wylicz", "raz na każde wyliczenie",
                  "kazde count", "każde count"],
                 ["materializacj", "materializ", "tolist", "bufor"],
                 ["predykat", "lambda"],
                 ["zmienił się", "zmienil sie", "zmiana źródła", "zmiana zrodla"],
                 ["licznik", "profil", "miniprofiler"],
             ]), ["dwa razy", "dwukrotnie", "tylko dwa", "exactly two"]),
             solution=(
                 'a) Dwa WYLICZENIA zapytania (raz na każde `Count()`), ale predykat '
                 'wykonuje się DLA KAŻDEGO ELEMENTU przy każdym wyliczeniu: N razy za '
                 'pierwszym razem i N+1 po dopisaniu — łącznie N+(N+1) wywołań predykatu, '
                 'bo LINQ jest odroczone (deferred execution).\n'
                 'b) `a` i `b` mogą się różnić, bo zmienił się stan źródła: między wywołaniami zmieniona '
                 'kolekcja źródłowa — zapytanie czyta ją w momencie wyliczania, nie '
                 'utworzenia.\n'
                 'c) `ToList()` materializuje wynik: wykonuje zapytanie raz i zapamiętuje '
                 'kolejność elementów, więc dalsze operacje nie widzą zmian źródła.\n'
                 'd) Wykrycie: licznik w predykacie, logowanie, profilowanie '
                 '(MiniProfiler), albo code review pod kątem wielokrotnego wyliczenia '
                 'tego samego `IEnumerable`.'
             ),
             expect="Odroczona (deferred) ewaluacja: zapytanie wykonuje się dopiero przy wyliczeniu — każdy element przetwarzany jest osobno; zmiana źródła daje inne wyniki. ToList materializuje wynik do bufora (materializacja). Dwa wyliczenia od nowa — wykryjesz to profilem albo licznikiem. Predykat lambda uruchamiany jest osobno dla każdego elementu.")
]


def fill() -> None:
    register(_T)
