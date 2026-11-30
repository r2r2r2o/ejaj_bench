# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vb-v-idisposable-sr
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
"""vb-v-idisposable-sr — VB.NET: IDisposable, Using i wyjątek w Dispose

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-v-idisposable-sr", domain="vbnet", tags=["statyczna"], level=5,
             title="VB.NET: IDisposable, Using i wyjątek w Dispose",
             prompt=(
                 "Klasa trzyma otwarty strumień i zwalnia go ręcznie, bez pomocy kompilatora. "
                 "Samo zwolnienie kończy się wyjątkiem, a obiekt powstał wewnątrz bloku obsługi "
                 "błędów. Opisz skutki i popraw implementację."
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["using", "użyj bloku using", "instrukcja using"],
                 ["dispose", "zwolnij", "zwalnia"],
                 ["finally", "try finally", "gwarancj"],
                 ["gcfinalize", "finaliz", "destruktor", "suppressfinalize"],
                 ["wyjątek", "rzuca", "przerwan", "wyciek"],
                 ["idempotentn", "wielokrotn", "disposed", "flaga"],
             ]),
             solution=(
                 "Bez `Using` zwolnienie zależy od tego, czy ktoś wywoła `Dispose` — a jeśli "
                 "metoda rzuca WYJĄTEK w środku, sterowanie idzie do `Finally`/`Catch` i zasób "
                 "może nigdy nie zostać zwolniony (WYCIEK). Poprawnie: `Using ... End Using`, "
                 "które gwarantuje wywołanie przez `Finally`. W samej implementacji: trzymać flagę "
                 "`disposed` (metoda ma być IDEMPOTENTNA przy wielokrotnym wywołaniu), nie rzucać "
                 "z `Dispose`, wołać `GC.SuppressFinalize(Me)`, a zwalnianie pól robić w `Finally`."
             ),
             expect="Using = Finally; flaga disposed, brak wyjątków, SuppressFinalize.")
]


def fill() -> None:
    register(_T)
