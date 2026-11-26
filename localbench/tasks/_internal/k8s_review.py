"""Wąskie kontrole wybranych błędnych sformułowań F0226–F0229."""
import re
from localbench.util import fold_diacritics


def wrap(base, case):
    def ev(text, reference=''):
        score, detail = base(text, reference)
        body = fold_diacritics(text or '').lower()
        if case == 'qos':
            bad = bool(re.search(r'\bbez\s+requests?\b[^.;\n]{0,160}\bbesteffort\b', body) or
                       re.search(r'\blimit\s*=\s*request\b[^.;\n]{0,80}\b(?:burstable|besteffort)\b', body))
        elif case == 'memory':
            bad = any(not re.search(r'\bnie\s*$', body[max(0,m.start('verb')-15):m.start('verb')]) for m in re.finditer(r'\bprzekroczeni\w*\s+(?:zadan\w*|requests?)\b[^.;\n]{0,150}\b(?P<verb>usun\w*|zabij\w*|evict\w*|ewict\w*)', body))
        elif case == 'network':
            bad = bool(re.search(r'\bzapomniano\s+o\s+ruchu\s+odpowiedzi', body) or
                       re.search(r'\bosobn\w*\s+zasad\w*\s+dla\s+dns\s+i\s+sond', body))
        elif case == 'rollout':
            bad = bool(re.search(r'\bprzy\s+jednej\s+instancji\s+nie\s+ma\s+gdzie\s+sie\s+cofnac\s+bez\s+przerwy', body))
        else:
            bad = False
        return (min(score,.5), 'rozpoznana wybrana sprzeczność | '+detail) if bad else (score, detail)
    return ev
