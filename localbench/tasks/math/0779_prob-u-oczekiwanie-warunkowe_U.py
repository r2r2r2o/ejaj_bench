# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-u-oczekiwanie-warunkowe
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""prob-u-oczekiwanie-warunkowe — Probabilistyka: wartość oczekiwana pod warunkiem (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prob-u-oczekiwanie-warunkowe", domain="probabilistyka", level=6,
             tags=["edge"],
             title="Probabilistyka: wartość oczekiwana pod warunkiem (U)",
             prompt=(
                 "Zmienna losowa X przyjmuje wartości 0, 1, 2 z prawdopodobieństwami "
                 "odpowiednio 0,5; 0,3; 0,2. Naiwny rachunek „E[X | X ≥ 1] = E[X] = 0,7” jest "
                 "błędny. Policz poprawnie: warunkową wartość oczekiwaną, nowy rozkład i wyjaśnij, "
                 "dlaczego nie wolno po prostu podstawić średniej z całego rozkładu."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["normaliz", "unormow", "podzielic przez 0,5", "podziel przez 0,5",
                  "dzielimy przez 0,5", "przeskalow"],
                 ["0,6", "0,60", "60%"],
                 ["0,4", "0,40", "40%"],
                 ["1,4", "1.4", "1,40", "7/5"],
                 ["obcina", "obcina rozkład", "obcina rozklad", "przestrzega", "odrzuca",
                  "wyrzuca", "nie jest ta sama"],
             ]),
             solution=(
                 "Warunkowanie ZMIENIA rozkład: zdarzenie „X ≥ 1” wyrzuca wartość 0, więc stare "
                 "prawdopodobieństwa przestają się sumować do jedynki i trzeba je UNORMOWAĆ "
                 "(PODZIELIĆ przez 0,5 = 0,3 + 0,2). Nowy rozkład to P(1) = 0,3/0,5 = 0,6 oraz "
                 "P(2) = 0,2/0,5 = 0,4; MASY prawdopodobieństwa się ZMIENIŁY (z 0,3; 0,2 na 0,6; "
                 "0,4). Wtedy E[X | X ≥ 1] = 1·0,6 + 2·0,4 = **1,4**, a nie 0,7. Nie wolno "
                 "podstawić średniej z całego ROZKŁADU, bo warunkowanie PRZESTRZEGA zbiór wartości "
                 "do podzbioru (OBCINA rozkład) — to nie jest ta sama zmienna losowa. Średnia 0,7 "
                 "miesza przypadki z X = 0, których już nie ma. Wartość 1,4 jest wyższa od 0,7 "
                 "dokładnie dlatego, że ODRZUCILIŚMY zera: typowy błąd „średnia bez zer jest "
                 "taka sama” łamie normalizację."
             ),
             expect="Nowy rozkład: P(1)=0,6, P(2)=0,4 (normalizacja przez 0,5); E[X|X≥1] = 1,4, "
                    "nie 0,7 — warunkowanie obcina rozkład.")
]


def fill() -> None:
    register(_T)
