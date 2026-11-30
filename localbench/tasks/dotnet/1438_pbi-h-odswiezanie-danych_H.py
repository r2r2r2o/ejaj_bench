# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pbi-h-odswiezanie-danych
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
"""pbi-h-odswiezanie-danych — Power BI: raport pokazuje dane sprzed tygodnia

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pbi-h-odswiezanie-danych", domain="powerbi", level=4,
             tags=["edge", "statyczna"],
             title="Power BI: raport pokazuje dane sprzed tygodnia",
             prompt=(
                 "Raport w usłudze pokazuje dane starsze niż w źródle. Wyjaśnij, gdzie szukać "
                 "przyczyny i jakie warunki muszą być spełnione, by odświeżenie się udało."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["odświeżan", "odswiezan", "harmonogram", "zaplanowan", "wyzwalacz", "wyzwalacz", "trigger"],
                 ["bram", "gateway", "brama", "połączen", "polaczen", "sieć", "siec", "dostęp"],
                 ["poświadczen", "poswiadczen", "uwierzytelnien", "login", "hasło", "haslo", "wygas"],
                 ["historia", "dziennik", "log", "błąd", "blad", "status", "ostrzeżen", "ostrzezen"],
             ]),
             solution=(
                 "Najpierw HISTORIA odświeżeń: pokazuje, czy próba była, kiedy i z jakim BŁĘDEM "
                 "(albo OSTRZEŻENIEM o częściowym powodzeniu). Typowe przyczyny: (1) HARMONOGRAM "
                 "nie jest włączony albo wygasł; (2) źródło jest lokalne i wymaga BRAMY, która "
                 "jest offline albo nie ma aktualnych POŚWIADCZEŃ; (3) POŚWIADCZENIA do źródła "
                 "wygasły (zmiana hasła, wygaśnięcie tokenu), więc uwierzytelnienie pada; (4) "
                 "odświeżenie się udało, ale raport pokazuje zbuforowane dane, bo nie odświeżono "
                 "widoku albo zapytanie jest oparte na starym wyciągu; (5) dane w źródle są "
                 "zasilane wolniej, niż zakładano — problem jest po stronie potoku, nie raportu. "
                 "Kolejność diagnozy: historia → poświadczenia → brama → harmonogram → źródło."
             ),
             expect="Historia odświeżeń pokazuje błąd; harmonogram, brama, wygasłe poświadczenia, opóźnienie źródła.")
]


def fill() -> None:
    register(_T)
