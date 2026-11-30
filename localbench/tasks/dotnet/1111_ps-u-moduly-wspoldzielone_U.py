# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ps-u-moduly-wspoldzielone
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
"""ps-u-moduly-wspoldzielone — PowerShell: trzy zespoły kopiują te same funkcje pomocnicze

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ps-u-moduly-wspoldzielone", domain="powershell", level=6,
             tags=["statyczna"],
             title="PowerShell: trzy zespoły kopiują te same funkcje pomocnicze",
             prompt=(
                 "Trzy zespoły utrzymują niemal identyczne funkcje pomocnicze, kopiowane między "
                 "skryptami. Opisz, jak zrobić z tego jedno wspólne źródło, którym da się "
                 "bezpiecznie posługiwać, i co może pójść nie tak."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["moduł", "modul", "pakiet", "bibliotek", "galeri", "repozytori"],
                 ["wersj", "numer", "semantyczn", "zgodnośc", "zgodnosc", "kompatybiln"],
                 ["podpis", "sygnatur", "certyfikat", "zaufan", "integralnośc", "integralnos"],
                 ["zależnośc", "zaleznosc", "wymagan", "minimum", "zakres", "przypię", "przypie"],
                 ["test", "walidacj", "sprawdzen", "potoku", "pipeline", "automatyczn", "przegląd", "przeglad"],
             ]),
             solution=(
                 "Wspólne funkcje wydzielić do MODUŁU publikowanego w PAKIECIE w wewnętrznym "
                 "REPOZYTORIUM/GALERII, a skrypty mają go tylko importować — zero kopiowania. "
                 "Kluczowe elementy: WERSJONOWANIE semantyczne i zasada ZGODNOŚCI wstecz, bo "
                 "trzy zespoły będą aktualizować w różnym tempie; PODPIS cyfrowy i reguła "
                 "ZAUFANIA, żeby podmieniony pakiet nie wykonał się po cichu; jawne "
                 "ZALEŻNOŚCI z WYMAGANIEM MINIMALNEJ wersji i PRZYPIĘCIEM zakresu wersji w "
                 "skryptach produkcyjnych. Co może pójść nie tak: moduł staje się wąskim gardłem "
                 "(wszyscy czekają na jedną zmianę), „drobne” zmiany łamią zgodność i psują "
                 "skrypty zespołów, które nie aktualizowały, brak TESTÓW i WALIDACJI w POTOKU "
                 "sprawia, że błąd trafia do wszystkich naraz, a nieaktualizowany skrypt cicho "
                 "korzysta ze starej wersji przez miesiące. Dlatego potrzebny jest PRZEGLĄD zmian "
                 "i AUTOMATYCZNE testy modułu przed publikacją."
             ),
             expect="Moduł w wewnętrznym repozytorium, wersjonowanie i zgodność, podpis i zaufanie, przypięte zależności, testy w potoku.")
]


def fill() -> None:
    register(_T)
