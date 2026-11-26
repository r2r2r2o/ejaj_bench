"""fil-h-quine — Metafizyka: nieodróżnialność (Quine)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _quine_rowniewaznosc(text: str, _reference: str = '') -> tuple[float, str]:
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or '').lower())
    same = any(x in body for x in ('nie sa rozne empirycznie', 'empirycznie nieodroznialn', 'nieodroznialn empirycznie', 'empirycznie rownowazn', 'empirycznie nierozroznialn'))
    name = any(x in body for x in ('quine', 'holizm', 'niedookreslen'))
    return (1.0, 'równoważność i nazwa') if same and name else (0.0, 'wymagana równoważność empiryczna i nazwa podejścia')

_T: list[Task] = [
    Task(key="fil-h-quine", domain="filozofia", difficulty=3, tags=["edge"],
             title="Metafizyka: nieodróżnialność (Quine)",
             prompt=(
                 "Dwie hipotezy: (A) „świat istnieje, a w nim jabłka”, (B) „świat istnieje, "
                 "a w nim jabłka i dodatkowo nieobserwowalne dusze jabłek”. Skoro żadnych "
                 "dusz nie da się zaobserwować i nie wywołują obserwowalnych skutków, "
                 "czy hipotezy są różne empirycznie? Nazwij pokrewne podejście Quine’a."
             ),
             max_tokens=500,
             evaluator=_quine_rowniewaznosc,
             solution="Hipotezy są empirycznie nieodróżnialne. Quine: nie ma faktów rozstrzygających poza całością doświadczenia (holizm potwierdzania), więc wybieramy prostszą.",
             expect="Hipotezy są empirycznie nieodróżnialne. Quine: nie ma faktów "
                    "decydujących o wyborze teorii poza całością doświadczenia (holizm "
                    "potwierdzania) — ale można wybrać prostszą (brzytwa).")
]


def fill() -> None:
    register(_T)
