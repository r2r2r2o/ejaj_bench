# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ef-v-tracking-nadpisuje-zmiany
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=bazy_orm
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
"""ef-v-tracking-nadpisuje-zmiany — EF Core: śledzenie nadpisuje cudze zmiany (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ef-v-tracking-nadpisuje-zmiany", domain="entityframework", level=5,
             tags=["statyczna"],
             title="EF Core: śledzenie nadpisuje cudze zmiany (V)",
             prompt=(
                 "Dwie instancje aplikacji czytają ten sam rekord; pierwsza zmienia cenę "
                 "i zapisuje, druga — mając w pamięci stare dane — zmienia opis i zapisuje. "
                 "Kiedy zmiana pierwszej instancji ginie, a kiedy nie? Wyjaśnij mechanizm "
                 "(co trafia do UPDATE), jak wykryć konflikt i jak go rozwiązać."
             ),
             max_tokens=900,
             evaluator=must_have([
                 # F0406: tracking jest na POZIOMIE WŁAŚCIWOŚCI (snapshot) — niezmienione
                 # lokalnie pole NIE trafia do SET. Utrata wymaga konfliktu o to samo
                 # pole albo pełnego Update() na odłączonej encji.
                 ["poziomie właściwości", "poziomie wlasciwosci", "poziom właściwości",
                  "poziom wlasciwosci", "tylko zmienione", "tylko zmodyfikowane",
                  "snapshot", "migawk", "nie trafia do set", "nie trafiają do set",
                  "property level", "porównuje ze stanem", "porownuje ze stanem"],
                 ["ostatni wygrywa", "last write", "nadpisuje zmiany", "nadpisuje cudz",
                  "to samo pole", "te same pola", "to samo pol", "wspólne pole",
                  "wspolne pole", "pełnego update", "pelnego update", "odłączonej encji",
                  "odlaczonej encji"],
                 ["rowversion", "token wersji", "tokenu wersji", "kolumn", "wersj"],
                 ["dbupdateconcurrencyexception", "dbupdateconcurrency"],
             ]),
             solution=(
                 "EF porównuje bieżące wartości z MIGAWKĄ (snapshotem) kontekstu na POZIOMIE "
                 "WŁAŚCIWOŚCI i do UPDATE wkłada tylko ZMIENIONE pola — niezmieniona lokalnie "
                 "cena NIE trafia do SET, choćby w bazie była już inna. Utrata zmiany wymaga "
                 "więc albo konfliktu o TO SAMO pole (wtedy „ostatni zapis wygrywa”), albo "
                 "pełnego update'u (`Update()` na odłączonej encji oznacza wszystko jako "
                 "Modified). Wykrycie: token współbieżności — kolumna `RowVersion` (token "
                 "wersji): przy zapisie EF dokłada warunek „wersja się nie zmieniła”, a przy "
                 "rozjeździe rzuca WYJĄTEK `DbUpdateConcurrencyException`. Obsługa: odświeżyć "
                 "encję, scalić zmiany pól albo pokazać użytkownikowi komunikat. Samo "
                 "`AsNoTracking` nic nie daje — ono tylko wyłącza ŚLEDZENIE przy odczycie."
             ),
             expect="UPDATE niesie tylko zmienione pola (poziom właściwości vs snapshot); utrata "
                    "przy tym samym polu albo pełnym Update → ostatni wygrywa; RowVersion daje "
                    "DbUpdateConcurrencyException.")
]


def fill() -> None:
    register(_T)
