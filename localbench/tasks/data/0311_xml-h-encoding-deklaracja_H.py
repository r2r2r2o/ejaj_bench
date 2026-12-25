# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=xml-h-encoding-deklaracja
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
"""xml-h-encoding-deklaracja — XML: deklaracja kodowania a rzeczywistość (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="xml-h-encoding-deklaracja", domain="xml", level=4, tags=["edge", "statyczna"],
             title="XML: deklaracja kodowania a rzeczywistość (hard)",
             prompt=(
                 "Plik XML deklaruje `encoding=\"ISO-8859-2\"`, ale jest zapisany w UTF-8. "
                 "Co się dzieje przy parsowaniu i jak to rozpoznać?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["deklaracj", "deklaracj", "prolog", "mowi", "mówi", "mowi", "nagłówek", "naglowek"],
                 ["parser", "parsow", "bibliotek", "lxml", "expat", "zauf"],
                 ["błęd", "blad", "błąd", "error", "niezgodn", "konflikt"],
                 ["znak", "ogonk", "ogonk", "krzak", "mojibake", "uszkodz"],
             ]),
             solution=(
                 "Parser ufa DEKLARACJI z prologu, nie zawartości pliku — zdekoduje bajty jako "
                 "ISO-8859-2, więc polskie znaki wyjdą jako krzaki, np. `Ä` zamiast `ą`. Błędu zwykle nie "
                 "będzie, bo w ISO-8859-2 każdy bajt ma znaczenie. Rozpoznanie: porównać deklarację z faktycznym kodowaniem "
                 "bajtów (np. sprawdzić BOM albo zdekodować oba sposoby). Poprawka: naprawić "
                 "deklarację albo przekodować plik — nigdy nie „łatać” przez podmianę znaków."
             ),
             expect="Parser ufa deklaracji → mojibake/błąd; trzeba zgodzić deklarację z bajtami.")
]


def fill() -> None:
    register(_T)
