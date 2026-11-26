"""winforms-u-doublebuffer — WinForms: migotanie własnej kontrolki

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="winforms-u-doublebuffer", domain="winforms", tags=["statyczna"], difficulty=5,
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
             expect="Double buffering + AllPaintingInWmPaint; bufor Bitmap; Invalidate(rect).")
]


def fill() -> None:
    register(_T)
