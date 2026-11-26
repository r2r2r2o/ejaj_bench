"""csv-h-quote-escape — CSV: podwójny cudzysłów w polu (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.util import fold_diacritics
from localbench.static_eval import must_have

def _csv_quote_eval(baza):
    """Wymaga dokładnego pola i opisu cytowania oraz podwojenia znaków."""
    from localbench.util import fold_diacritics
    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        raw = text or ""
        correct = '"Mówi ""cześć"" i wychodzi"' in raw
        body = fold_diacritics(raw.lower())
        wrapped = any(x in body for x in ("cudzyslow", "obejmuj", "otacz", "ujmuj", "cytow"))
        doubled = any(x in body for x in ("podwaj", "podwoj", "dwukrotn", "dwa cudzyslow", "zdublow"))
        if not correct:
            return 0.0, "wymagany dokładny zapis pola CSV"
        return (1.0, "ok") if wrapped and doubled else (0.5, "wyjaśnij cytowanie i podwojenie")
    _ev.requires = getattr(baza, "requires", None)
    return _ev

_T: list[Task] = [
    Task(key="csv-h-quote-escape", domain="csv", difficulty=3, tags=["edge", "statyczna"],
             title="CSV: podwójny cudzysłów w polu (hard)",
             prompt=(
                 "Chcesz zapisać w CSV jedno pole o wartości: "
                 "`Mówi \"cześć\" i wychodzi`. Jak MA WYGLĄDAĆ ten fragment pliku? "
                 "Podaj dokładny zapis i wyjaśnij regułę."
             ),
             max_tokens=450,
             evaluator=_csv_quote_eval(must_have([
                 ["\"\"", 'podwojny cudzysłów', 'podwoic cudzysłów'],
                 ["cudzysłow", "cudzyslow"],
                 ["podwojenie", "podwoić", "podwoic", "dwa cudzysłowy", "dwa cudzyslowy", "zdublowan"],
                 ["rfc 4180", "rfc4180", "standard", "konwencj"],
             ])),
             solution=(
                 'Pole zapisujemy w cudzysłowach, a każdy cudzysłów w środku podwajamy: '
                 '"Mówi ""cześć"" i wychodzi". Reguła pochodzi z RFC 4180: cudzysłów '
                 'wewnątrz pola cytowanego jest reprezentowany przez dwa cudzysłowy.'
             ),
             expect="Pole w cudzysłowach + każdy wewnętrzny cudzysłów podwojony.")
]


def fill() -> None:
    register(_T)
