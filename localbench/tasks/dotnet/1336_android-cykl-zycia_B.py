"""android-cykl-zycia — Android: cykl życia Activity (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _activity_lifecycle_eval(text: str, _reference: str = "") -> tuple[float, str]:
    import re
    body = (text or "").lower()
    starts = [re.search(r"\b" + name + r"\b", body) for name in ("oncreate", "onstart", "onresume")]
    order = all(starts) and starts[0].start() < starts[1].start() < starts[2].start()
    restored = any(x in body for x in ("onrestoreinstancestate", "savedinstance", "bundle"))
    if not order:
        return 0.0, "wymagana kolejność onCreate → onStart → onResume"
    return (1.0, "ok") if restored else (0.5, "brak odtworzenia stanu")

_T: list[Task] = [
    Task(key="android-cykl-zycia", domain="android", kind="text", difficulty=1,
             tags=["statyczna"],
             title="Android: cykl życia Activity (banalne)",
             prompt=("Wymień w kolejności wywołania cyklu życia Activity przy starcie aplikacji "
                     "i wyjaśnij, gdzie odtworzyć stan po obrocie ekranu."),
             max_tokens=900,
             evaluator=_activity_lifecycle_eval,
             expect="onCreate → onStart → onResume (przy starcie), potem onPause → onStop → onDestroy. "
                    "Przy obrocie Activity jest odtwarzana: stan zapisujesz w onSaveInstanceState, a "
                    "odczytujesz w onCreate/onRestoreInstanceState z Bundle.",
             solution="Start: onCreate → onStart → onResume. Zejście: onPause → onStop → onDestroy. "
                      "Obrót ekranu niszczy i tworzy Activity — stan w onSaveInstanceState(Bundle) "
                      "i odczyt w onCreate/onRestoreInstanceState.")
]


def fill() -> None:
    register(_T)
