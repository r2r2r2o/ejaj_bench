# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=anom-h-skoki-poziomu-a-pojedyncze-szczyty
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
"""anom-h-skoki-poziomu-a-pojedyncze-szczyty — Anomalie: seria skoków to nie to samo co szum (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="anom-h-skoki-poziomu-a-pojedyncze-szczyty", domain="anomalie", level=4,
             tags=["edge"],
             title="Anomalie: seria skoków to nie to samo co szum (H)",
             prompt=(
                 "W danych z czujnika jest zbiór wartości odstających: 20 pojedynczych punktów "
                 "rozrzuconych po całym okresie i jedno miejsce, gdzie 20 punktów pod rząd leży "
                 "wysoko. Ktoś usuwa wszystkie tak samo. Wyjaśnij, dlaczego to błąd."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["szum", "zakłóc", "zakloc", "artefakt", "błęd", "bled", "incydental"],
                 ["trwał", "trwale", "poziom", "przesunięc", "przesunieci", "zmian", "reżim", "rezim"],
                 ["kontekst", "otoczeni", "sąsiedz", "sasiedz", "sąsiedztw", "sasiedztw", "lokaln"],
                 ["zachować", "zachowac", "zbadać", "zbadac", "opisać", "opisac", "oznaczyć",
                  "oznaczyc", "adnotacj", "nie wolno usuwa"],
                 ["przyczyn", "usterk", "awari", "kalibracj", "otoczenia", "warunk"],
             ]),
             solution=(
                 "Pojedyncze punkty rozrzucone w czasie mają cechy SZUMU albo BŁĘDU POMIARU — "
                 "zwykle nie wnoszą informacji o stanie i usuwa się je filtrem odpornym. Ale 20 "
                 "punktów POD RZĄD w tym samym miejscu to nie szum, tylko TRWAŁE PRZESUNIĘCIE "
                 "POZIOMU (zmiana reżimu pracy, awaria czujnika, zmiana warunków otoczenia). "
                 "Odróżnia je KONTEKST i SĄSIEDZTWO: szum nie powtarza się w kolejnych próbkach, "
                 "a przesunięcie owszem. Usunięcie obu tym samym filtrem NISZCZY informację o "
                 "rzeczywistym zdarzeniu i maskuje PRZYCZYNĘ (usterkę, awarię, zmianę KALIBRACJI). "
                 "Właściwe postępowanie: punkty pojedyncze oznaczyć i odfiltrować jako artefakt, "
                 "a serię ZACHOWAĆ, ZBADAĆ i opisać jako zdarzenie — najlepiej przez detekcję "
                 "punktu zmiany, a nie filtr wartości odstających. Reguła: „odstający” nie znaczy "
                 "„błędny”."
             ),
             expect="""Pojedyncze punkty = szum/artefakt; seria = trwałe przesunięcie poziomu; filtry wartości odstających nie rozróżniają, seria wymaga zbadania przyczyny.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kontekst, otoczeni, sąsiedz, sasiedz, sąsiedztw, sasiedztw, lokaln, zachować, zachowac, zbadać, zbadac, opisać, opisac, oznaczyć, oznaczyc, adnotacj, nie wolno usuwa.""")
]


def fill() -> None:
    register(_T)
