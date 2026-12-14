# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wzorce-strategia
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""wzorce-strategia — Wzorzec Strategy: kiedy zamiast łańcucha if-ów

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wzorce-strategia", domain="wzorce", kind="text", level=2,
             tags=["statyczna"],
             title="Wzorzec Strategy: kiedy zamiast łańcucha if-ów",
             prompt=("Opisz wzorzec Strategy. Kiedy warto go użyć zamiast `if/else` lub `switch`? "
                     "Podaj przykład z kodu, który zastępujesz."),
             max_tokens=900,
             evaluator=must_have([
                 [["interfejs", "interface", "abstrakcj"]],
                 [["kontekst", "context", "klient"]],
                 [["if", "switch", "warunk"]],
                 [["wymienialn", "zamienn", "podmien", "wariant", "algorytm"]],
             ]),
             expect="Strategy wyciąga rodzinę algorytmów do wspólnego interfejsu, a kontekst "
                    "deleguje wywołanie do aktualnie wstrzykniętego wariantu. Zamiast rosnącego "
                    "`switch` po typie dodajesz nową klasę implementującą interfejs — bez zmiany "
                    "kodu, który jej używa (Open/Closed).",
             solution="Kontekst deleguje do wymiennego algorytmu przez wspólny interfejs. "
                      "Warto, gdy warianty często się zmieniają. Przykład: zamiast `switch` po "
                      "formacie pliku z gałęziami CSV i JSON wywołaj `strategy.export(data)`.")
]


def fill() -> None:
    register(_T)
