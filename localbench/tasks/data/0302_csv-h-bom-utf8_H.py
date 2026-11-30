# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=csv-h-bom-utf8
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
"""csv-h-bom-utf8 — CSV: BOM w pierwszej kolumnie (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="csv-h-bom-utf8", domain="csv", level=4, tags=["edge", "statyczna"],
             title="CSV: BOM w pierwszej kolumnie (hard)",
             prompt=(
                 "Plik CSV zapisany w Excelu otwiera się w Twoim skrypcie, ale pierwsza kolumna "
                 "nazywa się inaczej niż w nagłówku kodu i żadne `df['id']` nie działa. "
                 "Podaj przyczynę, mechanizm i poprawkę."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["bom", "byte order mark", "feff"],
                 ["pierwsz", "nagłówek", "naglowek", "pierwszej kolumn"],
                 ["utf-8-sig", "utf8-sig", "utf-8 sig", "encoding"],
                 ["niewidocz", "ukryty", "nie drukuje", "zero width", "nie widac", "nie widać"],
             ]),
             solution=(
                 "W pliku jest BOM (Byte Order Mark, U+FEFF) dopisany przez Excela. Przy czytaniu "
                 "jako `utf-8` znak zostaje w nazwie pierwszej kolumny — wygląda jak `id`, ale "
                 "to `\\ufeffid`, więc dopasowanie nie działa. Poprawka: czytać z `encoding='utf-8-sig'`, "
                 "albo usunąć BOM po wczytaniu. To znak niewidoczny, dlatego błąd jest mylący."
             ),
             expect="""BOM doklejony do nazwy pierwszej kolumny; leczy to encoding='utf-8-sig'.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: niewidocz, ukryty, nie drukuje, zero width, nie widac, nie widać.""")
]


def fill() -> None:
    register(_T)
