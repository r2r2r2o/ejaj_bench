"""fil-h-identycznosc — Metafizyka: statek Tezeusza

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _statek_kryterium(text: str, _reference: str = '') -> tuple[float, str]:
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or '').lower())
    clauses = re.split(r'[.;\n]', body)
    for clause in clauses:
        if re.search(r'(ciaglosc|ciaglosci|historyczn)', clause) and re.search(r'\b(pierwsz\w*|oryginaln\w* statek|wymienian\w* statek)\b', clause):
            if not re.search(r'(?:nie|nie jest)\s+(?:ten sam\s+)?pierwsz', clause):
                return 1.0, 'pierwszy statek według ciągłości'
        if re.search(r'(material|oryginaln\w* desk)', clause) and re.search(r'\b(drug\w*|odbudowan\w*|zlozon\w*)\b', clause):
            return 1.0, 'drugi statek według materiału'
    return 0.0, 'brak powiązania kryterium z uzasadnionym wyborem statku'

_T: list[Task] = [
    Task(key="fil-h-identycznosc", domain="filozofia", difficulty=3, tags=["edge"],
             title="Metafizyka: statek Tezeusza",
             prompt=(
                 "Statek Tezeusza: wymieniamy po kolei wszystkie deski. Potem z "
                 "oryginalnych desek składamy drugi statek. Który jest „tym samym” "
                 "statkiem? Odpowiedz, wskazując KRYTERIUM identyczności, którego używasz "
                 "(ciągłość / materiał / funkcja)."
             ),
             max_tokens=500,
             evaluator=_statek_kryterium,
             solution='Ciągłość historyczna wskazuje pierwszy statek, bo zachowuje nieprzerwaną linię wymian. Tożsamość materiału wskazuje drugi, złożony ze starych desek. Kryterium funkcjonalne wymaga dodatkowych informacji o funkcji obu statków; samo przyjęcie kryterium nie zawsze rozstrzyga wybór.',
             expect="Nie ma jednej odpowiedzi — zależy od przyjętego kryterium: ciągłość "
                    "historyczna wskazuje pierwszy, tożsamość materiału — drugi. "
                    "Dobra odpowiedź wskazuje konwencję, nie rozstrzyga arbitralnie.")
]


def fill() -> None:
    register(_T)
