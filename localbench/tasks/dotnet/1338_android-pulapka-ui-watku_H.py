# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=android-pulapka-ui-watku
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""android-pulapka-ui-watku — Android: pułapka pracy sieciowej na wątku głównym

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _android_two_io_eval(text: str, _reference: str = "") -> tuple[float, str]:
    body = (text or "").lower()
    explanation = any(x in body for x in ("zawiesz", "rysuje", "nie odpowiada", "zamraż", "blokuj"))
    coroutine = any(x in body for x in ("coroutine", "korutyn", "lifecyclescope", "viewmodelscope")) and "dispatchers.io" in body and any(x in body for x in ("dispatchers.main", "wraca na main", "wraca na wątek główny"))
    executor = any(x in body for x in ("executor", "thread pool", "pula wątków")) and any(x in body for x in ("runonuithread", "handler", ".post", "+ post"))
    score = 1.0 if explanation and coroutine and executor else (0.5 if explanation and (coroutine or executor) else 0.0)
    return score, f"skutek={explanation}, korutyny={coroutine}, executor={executor}"

_T: list[Task] = [
    Task(key="android-pulapka-ui-watku", domain="android", kind="text", level=4,
             tags=["statyczna", "edge"],
             title="Android: pułapka pracy sieciowej na wątku głównym",
             prompt=("Aplikacja rzuca `NetworkOnMainThreadException` albo ANR. Wyjaśnij, dlaczego "
                     "blokujące operacje sieciowe są tam zabronione i jak poprawnie pobrać dane "
                     "oraz pokazać je w interfejsie — opisz dwa podejścia i nazwij mechanizmy, "
                     "których używasz."),
             max_tokens=1000,
             evaluator=_android_two_io_eval,
             expect="Wątek główny obsługuje UI — blokujące I/O zawiesza rysowanie i prowadzi do ANR "
                    "(a od Honeycomb jest zakaz sieci na main thread). Poprawnie: praca w "
                    "`lifecycleScope` + `Dispatchers.IO`, a wynik w `Dispatchers.Main` (albo "
                    "klasycznie `Executor` + `runOnUiThread`).",
             solution="Main thread rysuje UI; blokujące I/O powoduje ANR i jest zabronione "
                      "(NetworkOnMainThreadException). Coroutines: lifecycleScope.launch { "
                      "withContext(Dispatchers.IO) { fetch() } } i aktualizacja w Dispatchers.Main. "
                      "Klasycznie: Executor + runOnUiThread/post.")
]


def fill() -> None:
    register(_T)
