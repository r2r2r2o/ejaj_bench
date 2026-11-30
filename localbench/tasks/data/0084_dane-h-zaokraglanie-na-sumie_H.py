# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=dane-h-zaokraglanie-na-sumie
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""dane-h-zaokraglanie-na-sumie — Dane: faktura zaokrąglona raz czy sto razy (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="dane-h-zaokraglanie-na-sumie", domain="dane",
             level=4, tags=["edge"],
             title="Dane: faktura zaokrąglona raz czy sto razy (H)",
             prompt=(
                 "Faktura ma 100 pozycji po 0,035 zł netto każda. System liczy VAT 23% od każdej "
                 "pozycji osobno, zaokrągla do groszy i sumuje. Klient twierdzi, że suma jest "
                 "zawyżona, bo „VAT liczy się od sumy”. Kto ma rację i jaka jest różnica?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["0,81", "0.81", "81 groszy", "0,805"],
                 ["3,50", "3.50", "3,5", "4,31", "4.31"],
                 ["0,19", "0.19", "19 groszy", "zawyż", "zawyzz", "zawyzenie"],
                 ["100 razy", "sto razy", "na każd",
                  "zaokrąglanie kumuluje", "kumuluj"],
                 ["błąd", "blad", "kumulacj", "narast"],
             ]),
             solution=("Przy zaokrągleniu do groszy 100 razy VAT z pozycji 0,035 zł to "
                       "100 × 0,01 = 1,00 zł. Licząc od sumy 3,50 zł netto, VAT wynosi "
                       "0,805 zł, czyli 0,81 zł: różnica to 0,19 zł. Zaokrąglanie pozycji "
                       "kumuluje różnice; ta kumulacja nie oznacza automatycznie błędu prawnego. "
                       "Dopuszczalność sposobu fakturowania zależy od jurysdykcji i konkretnych "
                       "zasad: w Polsce przepisy przewidują również sumowanie kwot podatku "
                       "z poszczególnych pozycji. Bez ustalenia metody nie da się stwierdzić, "
                       "że klient ma rację co do prawidłowości faktury."),
             expect="""Od sumy 0,81 zł; suma zaokrąglonych pozycji 1,00 zł, różnica 0,19 zł. Ocena prawna zależy od metody i przepisów.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: 3,50, 3.50, 3,5, 4,31, 4.31, 100 razy, sto razy, na każd, zaokrąglanie kumuluje, kumuluj, błąd, blad, kumulacj, narast.""")
]


def fill() -> None:
    register(_T)
