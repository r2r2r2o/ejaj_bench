# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cpp-h-referencja-do-obiektu-tymczasowego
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
"""cpp-h-referencja-do-obiektu-tymczasowego — C++: referencja do obiektu, który już nie istnieje (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cpp-h-referencja-do-obiektu-tymczasowego", domain="cpp",
             level=4, tags=["edge"],
             title="C++: referencja do obiektu, który już nie istnieje (H)",
             prompt=(
                 "Funkcja `const std::string& nazwa()` zwraca referencję utworzoną z wyrażenia "
                 "`std::string(\"abc\") + sufiks`. Kompilator przyjmuje kod bez ostrzeżeń, a "
                 "program wypisuje krzaki albo się wysypuje. Wyjaśnij, dlaczego zwracanie "
                 "samej stałej działa, a złożenie nie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["wydłuż", "wydluz", "przedłuż", "przedluz", "lifetime", "czas życia", "czas zycia"],
                 ["tymczasow", "temporary", "obiekt przejściow", "obiekt przejsciow"],
                 ["koniec pełnego wyrażen", "koniec pelnego wyrazen", "średnik", "srednik",
                  "koniec instrukcj", "koniec instrukcj"],
                 ["wisząc", "wisząc", "wiszacy", "dangling", "nie istnieje", "nie istnieje"],
                 ["zwracaj przez wartość", "przez wartość", "przez wartosc", "zwracaj wartość",
                  "zwracaj wartosc", "std::string nazwa"],
             ]),
             solution=(
                 "Reguła WYDŁUŻANIA CZASU ŻYCIA (lifetime) obiektu TYMCZASOWEGO (temporary) "
                 "przez bezpośrednie wiązanie z LOKALNĄ stałą referencją działa — ale `return` "
                 "to WYJĄTEK od tej reguły: reguła nie obejmuje zwracania referencji. W "
                 "`return std::string(\"abc\") + sufiks;` wynik operatora żyje tylko do KOŃCA "
                 "PEŁNEGO WYRAŻENIA (ŚREDNIK) — i to jest TEN przypadek. Przypisanie referencji "
                 "do literału (const std::string& r = z literałem) faktycznie żyje dłużej, "
                 "bo kompilator tworzy obiekt w miejscu zmiennej. Jednak w tym `return` "
                 "tymczasowy napis "
                 "powstaje jako wynik operatora, a referencja do niego wraca do wołającego "
                 "już po zakończeniu wyrażenia — obiekt zostaje zniszczony, a wołający dostaje "
                 "referencję WISZĄCĄ. Kompilator milczy, bo kod jest formalnie poprawny: "
                 "wiąże referencję, tylko obiekt przestaje istnieć (a przy zwracaniu referencji "
                 "nie ma obowiązku ostrzegać). Zwrócenie `const std::string&` do zmiennej "
                 "statycznej albo składowej obiektu, który żyje dłużej, działa poprawnie — i "
                 "dlatego ten błąd bywa niezauważany, dopóki nie pojawi się wyrażenie złożone. "
                 "Poprawka: ZWRACAJ PRZEZ WARTOŚĆ (`std::string nazwa()`), bo wtedy "
                 "kompilator stosuje elizję kopii i nie ma kosztu, a bezpieczeństwo jest "
                 "pełne; ewentualnie zwracaj `std::string_view` tylko na dane, które żyją "
                 "dłużej niż wynik. Zasada: referencja w wyniku jest dopuszczalna wyłącznie do "
                 "obiektu, który wołający ma podstawy uważać za trwały."
             ),
             expect="""Wydłużenie życia tymczasowego działa tylko do końca pełnego wyrażenia; zwracać przez wartość, nie przez referencję.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: koniec pełnego wyrażen, koniec pelnego wyrazen, średnik, srednik, koniec instrukcj, koniec instrukcj, wisząc, wisząc, wiszacy, dangling, nie istnieje, nie istnieje.""")
]


def fill() -> None:
    register(_T)
