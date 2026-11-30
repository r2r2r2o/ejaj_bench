# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=xml-u-mieszany-model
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""xml-u-mieszany-model — XML: model mieszany i jego modelowanie (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="xml-u-mieszany-model", domain="xml", level=6, tags=["statyczna"],
             title="XML: model mieszany i jego modelowanie (ultra hard)",
             prompt=(
                 "Potrzebujesz oznaczyć fragmenty tekstu (np. `<b>`, `<i>`) w akapitach. Jak "
                 "modelować to w XML i XSD, i co to robi z przetwarzaniem?"
             ),
             max_tokens=2000,
             evaluator=must_have([
                 ["mixed", "mixed=\"true\"", "mieszan", "model mieszany", "mixed"],
                 ["tekst i element", "tekstu i element", "przeplatan", "przeplata", "interlinia"],
                 ["text()", "węzły tekst", "wezly tekst", "in-order", "kolejno", "kolejność tekstu"],
                 ["sequence", "choice", "xs:choice", "wybór", "wybor", "naprzemien"],
                 ["normaliz", "whitespace", "białe znaki", "biale znaki", "spacj"],
                 ["nie można", "nie mozna", "utrudnion", "utrudnia", "komplikacj", "trudn"],
             ]),
             solution=(
                 "Model mieszany: w XSD `mixed=\"true\"` z `xs:choice` (np. `b|i|text`) powtarzanym, "
                 "co pozwala przeplatać tekst i elementy w dowolnej kolejności. W treści trzeba "
                 "czytać węzły `text()` i elementy W KOLEJNOŚCI dokumentu, bo znaczenie zależy od "
                 "interlinii (`<b>` na jednym słowie, nie na całym akapicie). Utrudnienia: białe "
                 "znaki i wcięcia stają się częścią treści (wymagają normalizacji), a mapowanie na "
                 "struktury typu „pole = string” nie działa — potrzebny jest model drzewiasty, co "
                 "komplikuje walidację i konwersję."
             ),
             expect="mixed=true + xs:choice + czytanie text() w kolejności; whitespace i model drzewiasty.")
]


def fill() -> None:
    register(_T)
