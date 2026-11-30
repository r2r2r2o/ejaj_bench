# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=winforms-u-doublebuffer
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
"""winforms-u-doublebuffer — WinForms: migotanie własnej kontrolki

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="winforms-u-doublebuffer", domain="winforms", tags=["statyczna"], level=6,
             title="WinForms: migotanie własnej kontrolki",
             prompt=(
                 "Rysowana własnoręcznie kontrolka migocze przy odświeżaniu. Opisz przyczynę i trzy "
                 "poziomy poprawy."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["doublebuffer", "podwójn"],
                 ["onpaint", "paint"],
                 ["invalidate", "refresh", "odśwież"],
                 ["setstyle", "allpaintinginwmppaint"],
                 ["bitmap", "graphics", "bufor"],
                 ["flicker", "migotani", "migan"],
             ]),
             solution=(
                 "Migotanie bierze się z tego, że każdy `Invalidate`/`Refresh` powoduje wywołanie "
                 "`OnPaint`, a tło jest czyszczone i rysowane osobno — użytkownik widzi stan "
                 "pośredni. Poziom pierwszy: `SetStyle(ControlStyles.OptimizedDoubleBuffer Or "
                 "ControlStyles.AllPaintingInWmPaint, True)`, czyli PODWÓJNE buforowanie i brak "
                 "czyszczenia tła. Poziom drugi: własny BUFOR — rysować do obiektu `Bitmap`/"
                 "`Graphics` w pamięci i przenosić gotowy obraz jednym wywołaniem. Poziom trzeci: "
                 "odświeżać tylko brudny prostokąt i przenosić kosztowne obliczenia poza `OnPaint`, "
                 "żeby paint był szybki, co redukuje widoczne MIGOTANIE."
             ),
             expect="""Double buffering + AllPaintingInWmPaint; bufor Bitmap; Invalidate(rect).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: doublebuffer, podwójn, setstyle, allpaintinginwmppaint, flicker, migotani, migan.""")
]


def fill() -> None:
    register(_T)
