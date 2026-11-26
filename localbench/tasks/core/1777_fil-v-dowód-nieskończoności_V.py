"""fil-v-dowód-nieskończoności — Logika: dowód przez sprzeczność

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _nieskonczonosc_pierwszych(text: str, _reference: str = '') -> tuple[float, str]:
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or '').lower())
    assumption = any(x in body for x in ('zalozmy', 'zalozenie', 'przypuscmy', 'zakladamy'))
    product = 'iloczyn' in body
    outside = any(x in body for x in ('spoza list', 'spoza tej list', 'nie dzieli sie', 'dzielnik pierwszy spoza', 'nowy dzielnik'))
    contradiction = 'sprzecznos' in body
    score = sum((assumption, product, outside, contradiction)) / 4
    return score, 'dowód: założenie, iloczyn, dzielnik spoza listy, sprzeczność'

_T: list[Task] = [
    Task(key="fil-v-dowód-nieskończoności", domain="filozofia", difficulty=4,
             title="Logika: dowód przez sprzeczność",
             prompt=(
                 "Udowodnij, że nie istnieje największa liczba pierwsza. "
                 "Zapisz dowód w 3 krokach i wskaż, gdzie użyto założenia nie wprost."
             ),
             max_tokens=600,
             evaluator=_nieskonczonosc_pierwszych,
             solution="Euklides: załóżmy skończenie wiele liczb pierwszych p1…pn. Ich iloczyn + 1 nie dzieli się przez żadne pi, więc ma dzielnik pierwszy spoza listy — sprzeczność.",
             expect="Euklides: załóż skończenie wiele liczb pierwszych p1…pn. Iloczyn + 1 "
                    "nie dzieli się przez żadne pi, więc ma dzielnik pierwszy spoza listy — "
                    "sprzeczność. Założenie nie wprost: „skończenie wiele”.")
]


def fill() -> None:
    register(_T)
