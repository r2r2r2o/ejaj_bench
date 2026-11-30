# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-v-kontener-di-cykl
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
"""cs-v-kontener-di-cykl — C#: cykl w DI (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cs-v-kontener-di-cykl", domain="csharp", level=5, tags=["statyczna"],
             title="C#: cykl w DI (very hard)",
             prompt=(
                 "Aplikacja nie startuje: kontener DI zgłasza cykl zależności. Jakie są przyczyny "
                 "i jak przerwać cykl bez łamania architektury?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["cykl", "cycle", "cykliczn", "pętl", "petl"],
                 ["konstruktor", "ctor", "wtrysk przez konstruktor", "zależność w konstruktorze"],
                 ["Lazy", "Func<", "fabryk", "delegat", "odrocz"],
                 ["interfejs", "rozdziel", "rozbij", "pośredni", "posredni", "wydziel"],
                 ["scoped", "transient", "singleton", "czas życia", "czas zycia", "lifetime"],
                 ["service locator", "IServiceProvider", "antywzorc", "antywzorec", "unikaj"],
             ]),
             solution=(
                 "Cykl oznacza, że A potrzebuje B w KONSTRUKTORZE, a B potrzebuje A — kontener nie "
                 "potrafi zbudować żadnego. Przerwanie: WYDZIELIĆ wspólną część do trzeciego "
                 "interfejsu, ROZBIĆ klasę albo ODROCZYĆ zależność (`Lazy<T>`, `Func<T>`, "
                 "fabryka), żeby jedno z nich powstało później. Trzeba też sprawdzić CZAS ŻYCIA: "
                 "singleton łapiący scoped to inny, często spotykany błąd konfiguracji. Nie "
                 "obchodzić tego przez `IServiceProvider` w środku klasy — to SERVICE LOCATOR, "
                 "antywzorzec, który chowa zależności."
             ),
             expect="""Cykl = wzajemne zależności w konstruktorach; rozbij/wydziel lub Lazy/Func; sprawdź lifetime.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: service locator, IServiceProvider, antywzorc, antywzorec, unikaj.""")
]


def fill() -> None:
    register(_T)
