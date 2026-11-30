# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cpp-u-wyjatek-w-destruktorze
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
"""cpp-u-wyjatek-w-destruktorze — C++: wyjątek w destruktorze podczas odwracania stosu (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cpp-u-wyjatek-w-destruktorze", domain="cpp",
             level=6,
             title="C++: wyjątek w destruktorze podczas odwracania stosu (U)",
             prompt=(
                 "Klasa w destruktorze wykonuje operację, która może rzucić wyjątek. Program "
                 "działa, dopóki wyjątek leci z normalnego kodu; gdy jednak obiekt jest "
                 "niszczony W TRAKCIE odwracania stosu przy innym wyjątku, proces kończy się "
                 "natychmiast. Wyjaśnij, dlaczego tak się dzieje, i podaj poprawkę."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["terminate", "std::terminate", "abort", "zakończeniu", "zakonczeniu", "koniec procesu"],
                 ["dwa wyjątki", "dwóch wyjątków", "drugi wyjątek", "drugiego wyjątku", "podwójn",
                  "podwojn"],
                 ["odwracani", "odwracan", "unwinding", "stosu", "stos"],
                 ["noexcept", "nie rzuca", "nie rzucać", "nie rzucac", "zakaz", "nie wolno rzucać"],
                 ["try", "catch", "połyk", "polyk", "złap", "zlap", "swallow"],
             ]),
             solution=(
                 "Dwie ODRĘBNE reguły kończą się tak samo. (1) Destruktory są domyślnie "
                 "NOEXCEPT: UCIECZKA wyjątku z funkcji NOEXCEPT woła std::TERMINATE (natychmiastowe "
                 "ZAKOŃCZENIE procesu) — NAWET GDY żaden inny wyjątek nie leci. Błąd „działa w "
                 "testach” tylko wtedy, gdy rzucający destruktor nie jest oznaczony noexcept "
                 "albo wyjątek zostaje złapany wyżej PRZED ucieczką z destruktora. (2) Gdy obiekt "
                 "jest niszczony W TRAKCIE ODWRACANIA STOSU (unwinding) przy innym wyjątku, "
                 "DRUGI wyjątek (DRUGIEGO wyjątku) z destruktora daje programowi DWA WYJĄTKI "
                 "(DWÓCH WYJĄTKÓW, PODWÓJNY problem) naraz — standard wymaga wywołania "
                 "std::TERMINATE, bez szansy na obsługę. Poprawka: destruktor NIE MOŻE RZUCAĆ "
                 "(NIE WOLNO RZUCAĆ, ZAKAZ; destruktor NIE RZUCA) — wszystkie operacje w nim "
                 "muszą być NOEXCEPT albo owinięte w `try`/`catch` z ZŁAPANIEM i ZALOGOWANIEM "
                 "(„POŁKNIĘCIEM”) wyjątku. Jeśli operacja naprawdę może zawieść, jej miejsce nie "
                 "jest w destruktorze: trzeba wystawić jawną metodę `close()`/`commit()`, którą "
                 "wołający wywoła i obsłuży, a destruktor traktować jako zabezpieczenie "
                 "awaryjne. Wzorzec: zasoby zwalniane w destruktorze powinny być zwalniane "
                 "bezwarunkowo (RAII), a operacje biznesowe — jawnie. Dodatkowo warto oznaczać "
                 "destruktory `noexcept` świadomie, bo to dokumentuje kontrakt i pozwala "
                 "kompilatorowi wykryć naruszenie."
             ),
             expect="""Dwa wyjątki naraz → std::terminate. Destruktor nie może rzucać: noexcept, try/catch w środku, jawna metoda zamykająca.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: odwracani, odwracan, unwinding, stosu, stos.""")
]


def fill() -> None:
    register(_T)
