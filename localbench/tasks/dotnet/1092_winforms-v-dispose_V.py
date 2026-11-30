# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=winforms-v-dispose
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
"""winforms-v-dispose — WinForms: zwalnianie zasobów (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="winforms-v-dispose", domain="winforms", level=5, tags=["statyczna"],
             title="WinForms: zwalnianie zasobów (very hard)",
             prompt=(
                 "Formularz tworzy `FileStream` w konstruktorze i nie zamyka go. "
                 "Po wielokrotnym otwarciu formularza proces trzyma uchwyty.\n"
                 "a) Jak nazywa się wzorzec, który to rozwiązuje?\n"
                 "b) Co dokładnie trzeba zrobić w `Dispose`?\n"
                 "c) Kiedy `Close()` usuwa formularz, a co trzeba zrobić z własnym strumieniem i modalnym dialogiem?\n"
                 "d) Co robi `using`?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["idisposable", "wzorzec dispose", "wzorzec idisposable"],
                 ["zwolnij", "zamknij", "nothing", "null"],
                 ["close", "filestream", "własny", "wlasny", "strumień", "strumien"],
                 ["try/finally", "deterministyczn", "natychmiast"],
             ]),
             solution=("a) Wzorzec IDisposable / Dispose. b) W Dispose(bool disposing), jeśli "
                       "disposing, zwolnij własny FileStream i wywołaj base.Dispose(disposing); "
                       "zabezpiecz się przed ponownym zwolnieniem. c) Zwykły niemodalny Form.Close "
                       "wywołuje Dispose formularza, ale własne pole strumienia wymaga sprzątania w "
                       "Dispose. Dialog pokazany przez ShowDialog wymaga jawnego Dispose; istnieją "
                       "też inne udokumentowane wyjątki. d) using to deterministyczne wywołanie "
                       "Dispose, również przy wyjątku, jak try/finally."),
             expect="""IDisposable i własny FileStream w Dispose; niemodalny Close zwykle wywołuje Dispose, modalny wymaga jawnego zwolnienia; using/try-finally.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zwolnij, zamknij, nothing, null, try/finally, deterministyczn, natychmiast.""")
]


def fill() -> None:
    register(_T)
