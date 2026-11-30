# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-u-wspolbieznosc-struktur
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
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
"""ds-u-wspolbieznosc-struktur — Struktury: struktura współdzielona przez wiele wątków

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ds-u-wspolbieznosc-struktur", domain="struktury_danych", level=6,
             title="Struktury: struktura współdzielona przez wiele wątków",
             prompt=(
                 "Ta sama struktura jest używana przez wiele wątków i pojawiają się błędy widoczne "
                 "tylko pod obciążeniem: zgubione elementy i sporadyczne zawieszenia. Opisz "
                 "sposoby rozwiązania i ich koszt."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["blokad", "mutex", "semafor", "krytyczn"],
                 ["właściciel", "wlasciciel", "kolejk", "przekazywan", "komunikat", "niemutowaln", "kopiow", "atomow", "cas"],
                 ["koszt", "rywalizacj", "kontencj", "opóźnien", "opoznien", "pamięc", "pamiec", "wydajnośc", "wydajnosc"],
             ]),
             solution=(
                 "Zgubione elementy i zawieszenia to objawy wyścigu: dwie zmiany naraz albo "
                 "odczyt w trakcie przebudowy. Warianty: (1) BLOKADA (MUTEX/ZAMKNIĘCIE) — prosta, "
                 "ale WĄSKI odcinek krytyczny ogranicza WSPÓŁBIEŻNOŚĆ i przy dużym RYWALIZACJI "
                 "powoduje SPADEK WYDAJNOŚCI; (2) struktura NIEMUTOWALNA — każda zmiana tworzy "
                 "KOPIĘ z poprawką, czytelnicy widzą spójny obraz bez blokad (koszt pamięci i "
                 "kopiowania); (3) JEDEN WŁAŚCICIEL — zmiany idą KOLEJKĄ do wątku, który jako "
                 "POJEDYNCZY modyfikuje strukturę i PRZEKAZUJE wynik (prosto i bez wyścigów); (4) "
                 "operacje ATOMOWE (CAS na wskaźniku z WERSJONOWANIEM) — najszybsze w wybranych "
                 "przypadkach, najtrudniejsze w utrzymaniu. Reguła: najpierw zmierzyć, potem "
                 "wybierać; w większości aplikacji wystarczy blokada z krótkim odcinkiem albo "
                 "właściciel, a skomplikowane rozwiązania bez pomiaru przynoszą błędy, nie "
                 "przyspieszenie."
             ),
             expect="Blokada z wąskim odcinkiem, niemutowalne kopie, pojedynczy właściciel z kolejką, operacje atomowe; koszt rywalizacji.")
]


def fill() -> None:
    register(_T)
