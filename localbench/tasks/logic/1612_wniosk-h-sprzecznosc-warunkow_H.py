# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wniosk-h-sprzecznosc-warunkow
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""wniosk-h-sprzecznosc-warunkow — Wnioskowanie: dwa warunki, jedno rozwiązanie (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wniosk-h-sprzecznosc-warunkow", domain="wnioskowanie", level=4,
             tags=["edge"],
             title="Wnioskowanie: dwa warunki, jedno rozwiązanie (H)",
             prompt=(
                 "Trzech kolegów — Adam, Borys i Cezary — ma różne zawody: lekarz, prawnik, "
                 "inżynier. Wiadomo, że Adam nie jest prawnikiem, a Cezary nie jest lekarzem "
                 "ani prawnikiem. Kto jest kim? Uzasadnij krok po kroku."
             ),
             max_tokens=700,
             evaluator=must_have([
                 # imiona są w treści zadania, więc same nie mogą dawać punktu —
                 # wymagamy PRZYPORZĄDKOWANIA (imię obok zawodu)
                 # UWAGA (B.2r): etykieta listy z markdownem („- **Adam** — lekarz”)
                 # po normalizacji daje „- **adam** - lekarz”, więc wzorzec
                 # „adam - lekarz" NIE trafia. Dodane warianty z gwiazdkami
                 # i formy odmienione („jest inżynierem” vs „jest inżynier”).
                 ["cezary — inzynier", "cezary - inzynier", "cezary jest inzynierem",
                  "cezary inzynier", "cezary: inzynier", "cezary – inzynier",
                  "cezary** - inzynier", "cezary musi byc inzynierem", "cezary to inzynier", "cezaremu jest inzynier"],
                 ["adam - lekarz", "adam jest lekarzem", "adam lekarz", "adam: lekarz",
                  "adam** - lekarz", "adam musi byc lekarzem", "adam to lekarz", "dla adama pozostaje lekarz"],
                 ["borys - prawnik", "borys jest prawnikiem", "borys prawnik", "borys: prawnik",
                  "borys** - prawnik", "borys musi byc prawnikiem", "borys to prawnik", "dla borysa prawnik", "dla borysa pozostaje prawnik"],
                 ["wyklucz", "wyklucza", "zostaje", "zostaje mu", "jedyne", "jedyn"],
             ]),
             solution=(
                 "Od najbardziej ograniczającego warunku: CEZARY nie jest LEKARZEM ani PRAWNIKIEM, "
                 "więc zostaje mu INŻYNIER. Skoro Cezary jest inżynierem, ADAM (który nie jest "
                 "PRAWNIKIEM) może być tylko LEKARZEM — inżynier jest już zajęty. Wtedy dla "
                 "BORYSA zostaje PRAWNIK. Sprawdzenie: wszystkie trzy zawody użyte raz, żaden "
                 "warunek niełamany. Odpowiedź: Adam — lekarz, Borys — prawnik, Cezary — inżynier."
             ),
             expect="Cezary inżynier (wyklucza lekarza i prawnika), Adam lekarz (nie prawnik), "
                    "Borys prawnik.")
]


def fill() -> None:
    register(_T)
