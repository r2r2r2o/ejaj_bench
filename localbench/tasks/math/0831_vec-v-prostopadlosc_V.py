"""vec-v-prostopadlosc — Wektory: prostopadłość i rzut (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _prostopadlosc(text: str, reference: str = '') -> tuple[float, str]:
    """Heurystyczne przypisanie czterech wyników do właściwych wielkości."""
    import re
    from localbench.util import fold_diacritics
    t = fold_diacritics((text or '').lower()).replace('−', '-')
    a = bool(re.search(r'(?<![\w])a\s*=\s*-(?:8\s*/\s*3|2[.,]667|2\s+2\s*/\s*3)(?![\d/])', t))
    coeff = bool(re.search(r'\b(?:t|wspolczynnik(?:\s+rzutu)?)\s*(?:t\s*)?(?:=|wynosi|to|jest)\s*0(?!\d|[.,]\d|/)', t))
    vector = bool(re.search(r'(?:wektor\s+rzutu|rzut(?:\s+u\s+na\s+w)?)\s*(?:jest|to|wynosi|=)?\s*(?:wektorem\s+)?(?:zerow\w*|\(\s*0\s*[,;]\s*0\s*\))', t))
    angle = bool(re.search(r'\b(?:prosty|prostym|90\s*(?:°|stopni))\b|90\s*°', t))
    ok = a and coeff and vector and angle
    return (1.0 if ok else 0.0), f'a={a} | wspolczynnik={coeff} | wektor={vector} | kat={angle}'

_T: list[Task] = [
    Task(key="vec-v-prostopadlosc", domain="wektory", difficulty=4,
             title="Wektory: prostopadłość i rzut (very hard)",
             prompt=(
                 "u = (3, 4) i w = (a, 2).\n"
                 "a) Dla jakiego a wektory są prostopadłe?\n"
                 "b) Dla takiego a oblicz rzut u na w (współczynnik i wektor rzutu).\n"
                 "c) Jaki jest kąt między u i w? Odpowiedz jednym słowem."
             ),
             max_tokens=650,
             evaluator=_prostopadlosc,
             solution=('a) a = -8/3. b) Współczynnik t = 0; wektor rzutu to (0, 0). '
                       'c) prosty. Iloczyn skalarny wynosi zero, a oba wektory są niezerowe.'),
             expect="a = −8/3; rzut zerowy (wektory prostopadłe); kąt 90°.")
]


def fill() -> None:
    register(_T)
