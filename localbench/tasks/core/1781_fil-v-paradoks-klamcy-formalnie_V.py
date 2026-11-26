"""fil-v-paradoks-klamcy-formalnie — Logika: formalizacja paradoksu kłamcy

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _paradoks_klamcy(text: str, _reference: str = '') -> tuple[float, str]:
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or '').lower())
    contradiction = 'sprzecznos' in body
    derivation = ('odwrotnie' in body and 'prawdziw' in body and 'falsz' in body) or bool(re.search(r'l\s*[=↔]\s*¬\s*l', body))
    repair = any(x in body for x in ('metajezyk', 'tarsk', 'semantyczn\u0061 domknietosc', 'wielowartosciow', 'odrzucamy dwuwartosciow', 'odrzucic dwuwartosciow', 'odrzucic samoodniesien'))
    score = sum((contradiction, derivation, repair)) / 3
    return round(score, 2), 'sprzeczność, wyprowadzenie i jedna z metod ograniczenia paradoksu'

_T: list[Task] = [
    Task(key="fil-v-paradoks-klamcy-formalnie", domain="filozofia", difficulty=4,
             title="Logika: formalizacja paradoksu kłamcy",
             prompt=(
                 "Zdanie L: „L jest fałszywe”. Załóż klasyczny rachunek zdań, w którym "
                 "każde zdanie ma dokładnie jedną z dwóch wartości. Wyprowadź sprzeczność "
                 "i powiedz, jakie założenie trzeba odrzucić, by jej uniknąć."
             ),
             max_tokens=600,
             evaluator=_paradoks_klamcy,
             solution='L = ¬L daje sprzeczność: prawdziwość L pociąga fałszywość i odwrotnie. Można odrzucić dwuwartościowość i badać odpowiednią logikę WIELOWARTOŚCIOWĄ; inna droga to podejście Tarskiego, ograniczające semantyczną domkniętość: predykat prawdy dla danego języka formułuje się w metajęzyku. Nie oznacza to zakazu wszelkiego samoodniesienia.',
             expect="L = ¬L → sprzeczność. Odrzucamy: dwuwartościowość (logiki wielowartościowe) "
                    "albo dopuszczalność samoodniesienia (Tarski: zakaz predykatu prawdy "
                    "w tym samym języku).")
]


def fill() -> None:
    register(_T)
