"""Ograniczona ocena warunkowej odpowiedzi F0218."""
import re
from localbench.util import fold_diacritics


def model_comparison(text, reference=''):
    body = fold_diacritics(text or '').lower()
    choices = '3b' in body and '7b' in body
    # Dobicie 2026-11-24: gołe „zależy” (np. śmieciowe „to zależy od kontekstu”)
    # domykało błędną odpowiedź do 1.0 — „zależy” wymaga konkretnego dopełnienia.
    _OD_CZEGO = (r'model\w*|zadani\w*|pomiar\w*|dan\w*|architektur\w*|trening\w*|'
                 r'benchmark\w*|test\w*|sprzet\w*|cpu|ram\w*|zasob\w*|kwant\w*|'
                 r'implement\w*|domen\w*|zastosowan\w*|przypad\w*|konkretn\w*|'
                 r'pamieci|oblicz\w*|rozm\w*|wersji|ilosci|szybk\w*|predk\w*|'
                 r'wydajn\w*|jakosc\w*')
    conditional = bool(re.search(
        r'(?:nie\s+da\s+sie\s+jednoznacznie|nie\s+mozna\s+jednoznacznie|'
        r'nie\s+sposob\s+jednoznacznie|brak\s+danych|nie\s+ma\s+uniwersaln\w*|'
        r'\bzalez\w*\s+od\s+(?:\S+\s+){0,3}?(?:' + _OD_CZEGO + r'))', body))
    evidence = bool(re.search(r'\b(?:benchmark\w*|pomiar\w*|zmierz\w*|mierzyc|test\w*|model\w*|zadani\w*|architektur\w*|wytrenowan\w*)', body))
    tradeoff = bool(re.search(r'\b(?:jakosc\w*|szybsz\w*|wolniejsz\w*|predkosc\w*|tok/s|wydajnosc\w*)', body))
    good = choices and conditional and evidence and tradeoff
    return (1.0 if good else 0.0), f'oba modele={choices} | warunkowosc={conditional} | kontekst={evidence} | kompromis={tradeoff}'
