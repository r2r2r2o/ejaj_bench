# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=winforms-u-layout-dpi
# verifier_kind=rubric_judge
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
"""winforms-u-layout-dpi — WinForms: DPI, AutoScaleMode i układ kotwiczony

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="winforms-u-layout-dpi", domain="winforms", tags=["statyczna"], level=6,
             title="WinForms: DPI, AutoScaleMode i układ kotwiczony",
             prompt=(
                 "Aplikacja ma działać poprawnie na monitorach o różnym zagęszczeniu pikseli i przy "
                 "zmianie rozdzielczości. Kontrolki są ustawione ręcznie przez współrzędne i wymiary, "
                 "a formularz ma wyłączone automatyczne dopasowywanie. Opisz, co pęknie i jak "
                 "zaprojektować układ."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["autoscalemode", "autoscale", "dpi"],
                 ["anchor", "dock", "tablelayoutpanel", "flowlayoutpanel"],
                 ["location", "size", "ręczn", "współrzędn"],
                 ["permonitor", "per monitor", "świadom", "dpi awareness"],
                 ["skalowan", "rozmiar czcionk", "font"],
                 ["przycinan", "nachodz", "ucieka", "nie mieści"],
             ]),
             solution=(
                 "Przy `AutoScaleMode = None` formularz nie skaluje niczego, więc przy wyższym DPI "
                 "kontrolki pozycjonowane ręcznie przez `Location`/`Size` będą za małe — tekst się "
                 "PRZYCINA albo kontrolki na siebie NACHODZĄ. Poprawnie: ustawić "
                 "`AutoScaleMode = Dpi` (albo Font), korzystać z `Anchor`/`Dock` oraz "
                 "`TableLayoutPanel`/`FlowLayoutPanel`, a nie ze współrzędnych. Dla wielu monitorów "
                 "potrzebne są manifesty PER MONITOR DPI AWARENESS — inaczej system skaluje okno "
                 "bitmapowo i obraz się rozmywa. Rozmiary czcionek i marginesy liczyć w jednostkach "
                 "skalowanych (SKALOWANIE od bieżącego DPI), nie w stałych pikselach."
             ),
             expect="""AutoScaleMode None = brak skalowania; Anchor/Dock/TableLayoutPanel, PerMonitor DPI.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: location, size, ręczn, współrzędn, przycinan, nachodz, ucieka, nie mieści.""")
]


def fill() -> None:
    register(_T)
