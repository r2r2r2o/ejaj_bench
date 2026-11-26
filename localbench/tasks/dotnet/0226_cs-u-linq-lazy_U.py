"""cs-u-linq-lazy — C#: LINQ, odroczone wykonanie i wielokrotne wyliczenie (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="cs-u-linq-lazy", domain="csharp", difficulty=5, tags=["statyczna"],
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
             expect="Predykat 2×; różnica bo źródło zmienione; ToList materializuje; wykrycie licznikiem.")
]


def fill() -> None:
    register(_T)
