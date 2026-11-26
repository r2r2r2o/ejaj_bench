"""Wąskie kontrole ustaleń F0270 i F0271, nie pełny parser semantyczny."""
import re
from localbench.util import fold_diacritics


def _matches(text, pattern):
    return bool(re.search(pattern, text))


def overfit_guard(base):
    def evaluate(text, reference=''):
        score, detail = base(text, reference)
        body = fold_diacritics(text or '').lower()
        # Tylko jawne, blisko położone przypisania. Negacja i inne sposoby
        # porównania wymagają osobnego rozumienia i nie są tu rozstrzygane.
        high = r'(?:wysok\w*|duz\w*|wieksz\w*)'
        low = r'(?:nisk\w*|mal\w*|mniejsz\w*)'
        err = r'(?:blad\w*|strat\w*|loss)'
        train = r'(?:trening\w*|trenujac\w*|train\w*)'
        valid = r'(?:walidac\w*|walidacyj\w*|testow\w*|validation\w*)'
        link = r'[^.;\n]{0,28}'
        reverse_train = _matches(body,rf'\b{high}\s+{err}{link}\b{train}|\b{err}{link}\b{train}{link}\b{high}')
        reverse_valid = _matches(body,rf'\b{low}\s+{err}{link}\b{valid}|\b{err}{link}\b{valid}{link}\b{low}|\b{valid}{link}\b{low}')
        negation = _matches(body,r'\b(?:nieprawda|nie\s+jest|nie\s+oznacza|bledn\w*\s+twierdzen\w*)\b')
        wrong = reverse_train and reverse_valid and not negation
        return (min(score, 0.0), 'odwrocony kierunek bledow | '+detail) if wrong else (score,detail)
    return evaluate


def leakage_guard(base):
    def evaluate(text, reference=''):
        score, detail = base(text, reference)
        body = fold_diacritics(text or '').lower()
        # Kategorie nie są automatycznym dowodem poprawności wyjaśnienia.
        leak = _matches(body, r'\b(?:wyciek\w*|leakage|target\s+leakage)\b')
        drift = _matches(body, r'\b(?:drift|przesunieci\w*\s+rozk[lł]ad\w*|zmian\w*\s+rozk[lł]ad\w*|rozn\w*\s+(?:miedzy\s+)?(?:danymi|dane)\s+produkcyj\w*)\b')
        other = _matches(body, r'\b(?:bledn\w*\s+(?:etykiet\w*|oznaczen\w*)|szum\w*\s+(?:etykiet\w*|danych)|niereprezentatywn\w*\s+(?:prob\w*|zbior\w*|walidacj\w*))\b')
        # Odrębna zła separacja czasowa może sama być typem wycieku; nie
        # zaliczamy jej jako drugiej przyczyny obok ogólnego wycieku.
        n = sum((leak, drift, other))
        return (min(score, .5), f'wykryto {n} kategorii przyczyn | '+detail) if n < 2 else (score, detail)
    return evaluate
