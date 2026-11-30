# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pbi-u-dane-w-czasie-rzeczywistym
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""pbi-u-dane-w-czasie-rzeczywistym — Power BI: pulpit ma pokazywać dane na bieżąco

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pbi-u-dane-w-czasie-rzeczywistym", domain="powerbi", level=6,
             tags=["statyczna"],
             title="Power BI: pulpit ma pokazywać dane na bieżąco",
             prompt=(
                 "Biznes chce pulpit z danymi sprzed paru chwil. Opisz możliwe sposoby "
                 "dostarczania danych i cenę, którą trzeba przedstawić, zanim ktoś obieca "
                 "aktualność co do chwili."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["tryb", "import", "directquery", "zapytanie bezpośrednie", "strumieniow", "hybryd"],
                 ["opóźnien", "opoznien", "sekund", "czas", "częstotliwośc", "czestotliwosc", "interwał", "interwal"],
                 ["obciążen", "obciazen", "wydajnośc", "wydajnosc", "limit platformy", "koszt"],
                 ["podsumowan", "wyciąg", "wyciag", "bufor", "próbkowan", "probkowan", "hybryd"],
                 ["kompromis", "wybór", "wybor", "kosztem", "ogranicz", "nie da się", "nie da sie", "świadom", "swiadom"],
             ]),
             solution=(
                 "Trzy tryby i każdy ma inną cenę. IMPORT: dane są kopiowane, zapytania szybkie, "
                 "ale OPÓŹNIENIE wynosi od minut do godzin i rośnie z rozmiarem. ZAPYTANIE "
                 "BEZPOŚREDNIE: brak opóźnienia kopii, ale każde pytanie OBCIĄŻA ŹRÓDŁO, a "
                 "wydajność zależy od źródła i sieci — przy wielu użytkownikach i złożonych "
                 "miarach staje się to wąskim gardłem. STRUMIENIOWANIE: dane płyną na bieżąco, "
                 "ale tylko dla prostych agregatów i małych objętości, bez historii i z "
                 "ograniczeniami. Hybryda: szczegóły w IMPORT, świeże podsumowania w "
                 "ZAPYTANIU BEZPOŚREDNIM, połączone relacją — dobry kompromis. Co trzeba "
                 "uczciwie powiedzieć biznesowi: „na żywo” oznacza realne KOSZTY (obciążenie "
                 "źródła, limity platformy, wyższy rachunek) i OGRANICZENIA (historia, złożone "
                 "miary, liczba odbiorców). Zwykle rozwiązaniem jest skrócenie INTERWAŁU i "
                 "AGREGACJE, nie strumień. Kluczowa decyzja: jaka FRESZOWOŚĆ naprawdę zmienia "
                 "decyzję biznesową."
             ),
             expect="Import, DirectQuery i strumień z różnym opóźnieniem i obciążeniem; hybryda i agregacje, świadomy koszt świeżości.")
]


def fill() -> None:
    register(_T)
