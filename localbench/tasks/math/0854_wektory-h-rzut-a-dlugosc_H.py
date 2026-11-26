"""wektory-h-rzut-a-dlugosc — Wektory: rzut a długość (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _rzut_dlugosci(text: str, reference: str = '') -> tuple[float, str]:
    """Rozpoznaje liczby przypisane do obu pytanych długości, nie same cyfry."""
    import re
    from localbench.util import fold_diacritics
    t = fold_diacritics((text or '').lower())
    t = re.sub(r'\\(?:boxed|fbox)\s*\{([^{}]+)\}', r'\1', t)
    t = re.sub(r'\\[()\[\]]|[*`$]', '', t)
    value = r'(-?\d+(?:[.,]\d+)?|trzy\b|piec\b)(?!\w|[.,]\d|\s*[/^×+])'

    def correct(label, expected):
        # Nie przeskakuj cezury, obcej liczby ani pierwszego znaku '='.
        pattern = (rf'\bdlugosc\s+{label}[^;\n.\d:=]{{0,50}}?'
                   rf'(?:\b(?:wynosi|to|jest)\b|=|:)\s*(?:wiec\s+)?{value}')
        numbers = {'trzy': '3', 'piec': '5'}
        values = [m.group(1) for m in re.finditer(pattern, t)]
        return bool(values) and all(float(numbers.get(n, n).replace(',', '.')) == expected for n in values)

    projection = correct(r'(?:rzutu|projekcji)\b', 3)
    vector = correct(r'(?:samego\s+)?wektora\b', 5)
    return 0.5 * (projection + vector), f'dlugosc rzutu={projection} | wektora={vector}'

_T: list[Task] = [
    Task(key='wektory-h-rzut-a-dlugosc', domain='wektory', difficulty=3, tags=["edge"],
             title='Wektory: rzut a długość (H)',
             prompt='Wektor (3, 4) rzutujemy na kierunek osi X. Ile wynosi długość rzutu i ile długość samego wektora?',
             max_tokens=900,
             evaluator=_rzut_dlugosci,
             solution='Długość rzutu na oś X wynosi 3; długość samego wektora wynosi 5, bo √(3² + 4²) = 5.',
             expect='Rzut na oś X: długość 3 (składowa x). Długość wektora: √(3²+4²) = 5. Rzut jest krótszy lub równy długości wektora.')
]


def fill() -> None:
    register(_T)
