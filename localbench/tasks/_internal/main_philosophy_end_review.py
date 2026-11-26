"""Wybrane sprzeczności historycznych rubryk; bez ogólnej analizy filozoficznej."""
import re
from localbench.util import fold_diacritics

def guard(base,kind):
    def evaluate(text,reference=''):
        score,detail=base(text,reference); body=fold_diacritics(text or '').lower()
        if kind=='sorites':
            bad=bool(re.search(r'\bblad[^.;\n]{0,60}(?:zalozen\w*|zalozenie)[^.;\n]{0,70}\bostr\w*\s+granic\w*',body))
        elif kind=='kant':
            bad=bool(re.search(r'\bwspolczesnie\s+jest\s+analityczn\w*[^.;\n]{0,100}\baksjomat\w*\s+arytmetyki\s+peano',body))
        elif kind=='evil':
            bad=bool(re.search(r'\bkazd\w*\s+dwa\s+przecz\w*\s+trzeciemu',body))
        elif kind=='will':
            bad=bool(re.search(r'\bdeterminizm\b[^.;\n]{0,90}\bwolna\s+wola\b[^.;\n]{0,90}\bodpowiedzialnosc\w*\s+moraln\w*[^.;\n]{0,40}\brazem\s+sprzeczn\w*',body))
        else:raise ValueError(kind)
        return (min(score,.5) if bad else score),('wybrana historyczna sprzeczność | ' if bad else '')+detail
    evaluate.requires=getattr(base,'requires',[])
    return evaluate
