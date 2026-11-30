# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=csv-v-kodowanie-mixed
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
"""csv-v-kodowanie-mixed — CSV: dwa kodowania w jednym pliku (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="csv-v-kodowanie-mixed", domain="csv", level=5, tags=["statyczna"],
             title="CSV: dwa kodowania w jednym pliku (very hard)",
             prompt=(
                 "Plik CSV powstał przez dopisywanie danych z dwóch systemów: pierwsza część jest "
                 "w UTF-8, druga w Windows-1250. Wczytanie całości jako UTF-8 wywala się w środku "
                 "pliku. Jak to naprawić i jak nie powtórzyć błędu?"
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["errors=", "errors='replace'", "errors='ignore'", "błędy kodowania", "bledy kodowania",
                  "zastępcz", "zastepcz"],
                 ["cp1250", "windows-1250", "1250"],
                 ["połow", "polow", "części", "czesci", "granicy", "w środku", "w srodku"],
                 ["detekcj", "wykry", "wykryj", "chardet", "charset-normalizer", "zgadni"],
                 ["jeden plik", "jedno kodowanie", "ujednolic", "konwersj", "przekodow"],
             ]),
             solution=(
                 "Nie da się zdekodować dwóch kodowań jednym `encoding` — trzeba znaleźć granicę "
                 "obu części i czytać je osobno, konwertując do UTF-8. Przy odczycie pomaga "
                 "`errors='replace'`, żeby nie wywalić się w połowie pliku, ale to tylko diagnoza, "
                 "nie poprawka. Docelowo: ujednolicić do jednego kodowania (cp1250 → UTF-8) i "
                 "wymusić je w systemie źródłowym; przy dużych plikach wykrywać kodowanie "
                 "(chardet/charset-normalizer) zamiast zgadywać."
             ),
             expect="""Znaleźć granicę, czytać osobno, zdekodować cp1250, ujednolicić do UTF-8.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: errors=, errors='replace', errors='ignore', błędy kodowania, bledy kodowania, zastępcz, zastepcz, połow, polow, części, czesci, granicy, w środku, w srodku, detekcj, wykry, wykryj, chardet, charset-normalizer, zgadni.""")
]


def fill() -> None:
    register(_T)
