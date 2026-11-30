# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rozum-h-ankieta-sumuje-sie-do-105
# verifier_kind=rubric_judge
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""rozum-h-ankieta-sumuje-sie-do-105 — Rozumowanie: 60% + 45% = 105%, czyli „niemal wszyscy” (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rozum-h-ankieta-sumuje-sie-do-105", domain="rozumowanie",
             level=4, tags=["edge"],
             title="Rozumowanie: 60% + 45% = 105%, czyli „niemal wszyscy” (H)",
             prompt=(
                 "W ankiecie 60% respondentów zadeklarowało, że umie programować, a 45%, "
                 "że zna angielski. Autor raportu pisze: „razem 105%, czyli niemal wszyscy "
                 "umieją jedno albo drugie”. Co jest nie tak w tym rozumowaniu i ile "
                 "naprawdę wynosi odsetek osób z co najmniej jedną z tych umiejętności?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["część wspóln", "czesci wspoln", "nakład", "naklad", "iloczyn zbior"],
                 ["odejm", "odją", "odja"],
                 ["suma", "sumę", "sumy"],
                 ["nie da się", "nie da sie", "nie wiadomo", "brakuje", "nieznan", "trzeba znać",
                  "trzeba znac"],
                 ["między 60", "miedzy 60", "od 60 do 100", "60–100", "60-100"],
             ]),
             solution=(
                 "Błąd jest podwójny. Po pierwsze, odsetki się NIE dodają, bo te same osoby "
                 "mogą umieć obie rzeczy — ich NAKŁADANIE się liczy dwa razy. Poprawnie: "
                 "|A ∪ B| = |A| + |B| − |A ∩ B|, czyli od SUMY 60% + 45% trzeba ODJĄĆ CZĘŚĆ "
                 "WSPÓLNĄ. Po drugie — i to jest sedno — tej części wspólnej z danych NIE DA SIĘ "
                 "odczytać: raport jej nie podaje, więc nie wiadomo, ile wynosi wynik. "
                 "Wiemy tylko, że część wspólna nie może przekroczyć 45% (mniej licznego zbioru), "
                 "a przy populacji 100% musi wynosić co najmniej 5%. Stąd odsetek osób z co "
                 "najmniej jedną umiejętnością leży MIĘDZY 60 A 100 procent, i dopiero dodatkowe "
                 "pytanie w ankiecie („znasz obie?”) pozwala podać jedną liczbę. Liczba 105% "
                 "jest zresztą wewnętrznie sprzeczna: żaden odsetek osób nie przekracza 100%."
             ),
             expect="""Trzeba odjąć część wspólną, a jej nie znamy: wynik leży między 60 a 100%, 105% jest niemożliwe.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: suma, sumę, sumy, nie wiadomo, brakuje, nieznan, trzeba znać, trzeba znac.""")
]


def fill() -> None:
    register(_T)
