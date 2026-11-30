# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-vhard-1-berkeley
# verifier_kind=rubric_judge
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
"""stat-vhard-1-berkeley — Statystyka: paradoks Berkeley na liczbach (ekstremalne)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="stat-vhard-1-berkeley", domain="statystyka", level=6,
             tags=["edge"],
             title="Statystyka: paradoks Berkeley na liczbach (ekstremalne)",
             prompt=("Przyjęcia na dwa kierunki:\n"
                     "• Kierunek A: mężczyźni 60/100, kobiety 25/50.\n"
                     "• Kierunek B: mężczyźni 5/50, kobiety 40/100.\n"
                     "Łącznie: mężczyźni 65/150 (43,3%), kobiety 65/150 (43,3%). "
                     "Policz odsetki przyjęć dla obu płci na każdym kierunku i porównaj z wynikiem "
                     "łącznym. Który kierunek faworyzuje kobiety, a który mężczyzn? Sprawdź na "
                     "liczbach, czy wynik łączny rzeczywiście ODWRACA kierunek zależności między "
                     "płcią a przyjęciem, i nazwij to, co pokazują te liczby."),
             max_tokens=600,
             # F0444: warstwy idą w PRZECIWNYCH kierunkach (A→M 60/50, B→K 40/10),
             # a łącznie jest remis 43,3:43,3 — nie ma klasycznego odwrócenia Simpsona
             # (to wymagałoby jednego kierunku w warstwach i przeciwnego łącznie).
             evaluator=must_have([
                 # UWAGA: gołe "a" łapało każdą literę — wymagamy nazwy kierunku/wniosku
                 [["60%", "50%", "0,6", "0,5", "0.6", "0.5",
                   "kierunek a faworyzuje mezczyzn",
                   "a faworyzuje mezczyzn", "na a mezczyzni", "w a mezczyzni"]],
                 [["40%", "10%", "0,4", "0,1", "0.4", "0.1",
                   "kierunek b faworyzuje kobiet",
                   "b faworyzuje kobiet", "na b kobiety", "w b kobiety"]],
                 [["13/30", "remis", "równe", "rowne", "takie same",
                   "nie odwraca", "nie ma odwrócenia", "nie ma odwrocenia",
                   "brak odwrócenia", "brak odwrocenia", "nie jest klasyczn",
                   "przeciwne kierunki", "przeciwnych kierunkach", "agregacj",
                   "simpson"]],
             ]),
             expect="Kierunek A faworyzuje mężczyzn (60/100 = 60% vs 25/50 = 50%), kierunek B "
                    "faworyzuje kobiety (40/100 = 40% vs 5/50 = 10%). Łącznie obie płcie mają "
                    "dokładnie 43,3% (65/150, remis), bo kobiety częściej aplikowały na "
                    "trudniejszy kierunek. To NIE jest klasyczne odwrócenie Simpsona: warstwy "
                    "idą w przeciwnych kierunkach, a agregacja daje remis, nie odwrócenie.",
             solution='KIERUNEK A FAWORYZUJE MĘŻCZYZN: przyjęto 60% mężczyzn (60/100) i 50% kobiet (25/50). KIERUNEK B FAWORYZUJE KOBIETY: przyjęto 40% kobiet (40/100) i tylko 10% mężczyzn (5/50). Łącznie obie płcie mają 43,3% (65/150 = 13/30, REMIS), bo kobiety składały się głównie na trudniejszy kierunek B, a mężczyźni na A. To NIE JEST klasyczne odwrócenie Simpsona: warstwy idą w PRZECIWNYCH KIERUNKACH, więc wynik łączny niczego nie odwraca — agregacja zmienia obraz (remis zamiast różnic), ale odwrócenie wymagałoby jednego kierunku w warstwach i przeciwnego łącznie.')
]


def fill() -> None:
    register(_T)
