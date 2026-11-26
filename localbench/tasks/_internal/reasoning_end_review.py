"""Wąskie kontrole przykładów F0257–F0261, nie dowód semantyki."""
import re
from localbench.util import fold_diacritics


def guard(base,kind):
    def evaluate(text,reference=''):
        score,detail=base(text,reference)
        body=fold_diacritics(text or '').lower()
        bad=False
        if kind=='sequence':
            lines=[s.strip() for s in body.splitlines() if s.strip()]
            first=bool(lines and re.fullmatch(r'nastepna\s*:\s*42\s*[.]?',lines[0]))
            reason=' '.join(lines[1:])
            product=(re.search(r'\bn\s*[·*x]?\s*\(\s*n\s*\+\s*1\s*\)',reason) or
                     re.search(r'\bn\s*(?:\^\s*2|²)\s*\+\s*n\b',reason) or
                     re.search(r'(?:kolejn\w*|sasiedn\w*)[^.;\n]{0,35}(?:liczb\w*|wyraz\w*)[^.;\n]{0,30}(?:mnoz\w*|iloczyn\w*)',reason))
            diffs=(re.search(r'(?:roznic\w*|przyrost\w*)[^.;\n]{0,65}(?:o\s*2|o\s*dwa|4\s*[,; ]\s*6\s*[,; ]\s*8\s*[,; ]\s*10)',reason))
            bad=not(first and (product or diffs))
        elif kind=='cake':
            # Odnotowane trzy pionowe przekroje dają 6 części; nie
            # sugerujemy, że wszystkie niepionowe konstrukcje są poprawne.
            vertical=bool(re.search(r'\b(?:trzy|3)\s+ciec\w*\s+pionow\w*',body) and re.search(r'\bdwa\s+rownoleg\w*',body))
            every=bool(re.search(r'\bkazd\w*\s+ciec\w*[^.;\n]{0,45}\bpodwaj\w*',body) and not re.search(r'\bnie\s+kazd\w*\s+ciec\w*',body))
            bad=vertical or every
        elif kind=='age':
            compact=re.sub(r'\s+','',body)
            bad=bool(re.search(r'(?:5|piec)[^.;\n]{0,70}(?:bledn\w*|rownan\w*)',body) and 'm+20=2c+20' in compact)
        elif kind=='witness':
            bad=bool(re.search(r'(?:rozni\w*|odrozn\w*|np\.)[^.;\n]{0,180}klamc\w*\s+nie\s+jest\s+sprawc\w*',body))
        elif kind=='sampling':
            bad=bool(re.search(r'\bznan\w*\s+kierunk\w*[^.;\n]{0,90}wieczor\w*[^.;\n]{0,60}sredni\w*\s+rosn\w*',body))
        else: raise ValueError(kind)
        return (min(score,.5) if bad else score),('wybrane niespójne lub brakujące uzasadnienie | ' if bad else '')+detail
    evaluate.requires=getattr(base,'requires',[])
    return evaluate
