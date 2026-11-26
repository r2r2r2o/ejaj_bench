"""Wybrane kontrole kontrprzykładów F0153; nie jest analizatorem dowodów."""
import re
from localbench.util import fold_diacritics


def vector_review(base, case):
    def ev(text, reference=''):
        score, detail = base(text, reference)
        body = fold_diacritics(text or '').lower().replace('−', '-')
        wrong = False
        if case == 'orientation':
            # Negacja bezpośrednio przed orzeczeniem nie jest twierdzeniem.
            for match in re.finditer(r'\bzgodnie\s+skierowan', body):
                prefix = body[max(0, match.start() - 25):match.start()]
                if not re.search(r'\bnie\s+(?:sa\s+|jest\s+)?$', prefix):
                    wrong = True
                    break
        elif case == 'triple':
            wrong = bool(re.search(r'iloczyn\s+mieszany\s*(?:wynosi|to|=)\s*-\s*15\b', body))
        elif case == 'basis':
            wrong = bool(re.search(r'(?:α|alfa)\s*=\s*(?:1\s*/\s*2|0[.,]5)\b', body) or re.search(r'(?:β|beta)\s*=\s*(?:3\s*/\s*2|1[.,]5)\b', body))
        elif case == 'range':
            wrong = bool(re.search(r'(?:\bod\s+0\s+do\s+8\b|\[\s*0\s*[,;]\s*8\s*\])', body))
        elif case == 'triangle':
            # Wymagamy jawnego czynnika 1/2; nie rozstrzyga on całej semantyki.
            has_half = bool(re.search(r'\bpolow\w*|1\s*/\s*2|½|0[.,]5|/\s*2\b', body))
            false_formula = bool(re.search(r'pole\s+trojkata\s+(?:wynosi|to|=)\s*\|\s*a\s*[×x*]\s*b\s*\|', body))
            wrong = not has_half or false_formula
        if wrong:
            return min(score, .5), 'brak poprawnej relacji lub rozpoznana błędna teza: ' + detail
        return score, detail
    ev.requires = getattr(base, 'requires', [])
    return ev
