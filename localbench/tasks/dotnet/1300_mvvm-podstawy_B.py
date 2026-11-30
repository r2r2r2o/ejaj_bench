# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mvvm-podstawy
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""mvvm-podstawy — MVVM: trzy warstwy i kierunek zależności (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mvvm-podstawy", domain="mvvm", kind="text", level=1,
             tags=["statyczna"],
             title="MVVM: trzy warstwy i kierunek zależności (banalne)",
             prompt=("Wzorzec MVVM dzieli aplikację na trzy warstwy. Opisz rolę każdej z nich, "
                     "powiedz, kto o kim wie (kierunek zależności), i wyjaśnij, czym warstwa "
                     "pośrednicząca różni się od kontrolera z MVC. Podaj nazwy warstw."),
             max_tokens=600,
             evaluator=must_have([
                 [["model"]],
                 [["view"]],
                 [["viewmodel"]],
                 [["binding", "powiazan", "wiazan"]],
                 [["controller", "kontroler"]],
             ]),
             expect="Model = dane i logika biznesowa. View = warstwa prezentacji (XAML), zna "
                    "ViewModel przez binding. ViewModel = stan i zachowanie widoku, nie zna View. "
                    "W MVC kontroler obsługuje żądanie i wybiera widok; w MVVM widok wiąże się z "
                    "ViewModellem deklaratywnie i nie ma kontrolera pośrodku.",
             solution="Model: dane i reguły. View: XAML, zna ViewModel przez binding (DataContext). "
                      "ViewModel: właściwości i komendy, nie zna View. W MVC kontroler pośredniczy "
                      "w żądaniu i wyborze widoku; w MVVM rolę tę przejmuje binding.")
]


def fill() -> None:
    register(_T)
