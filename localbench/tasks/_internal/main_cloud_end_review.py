"""Ograniczone historyczne sprzeczności; brak walidacji GCP/Kotlin/cloud."""
import re
from localbench.util import fold_diacritics

def guard(base,kind):
    def evaluate(text,reference=''):
        score,detail=base(text,reference)
        body=fold_diacritics(text or '').lower()
        bad=False
        if kind=='editor':
            bad=bool(re.search(r'\bedytor\b[^.;\n]{0,150}\bmodyfikowac\s+polityki\s+iam[^.;\n]{0,150}\bnadajac\s+role\s+wlasciciela',body))
        elif kind=='inherit':
            bad=bool(re.search(r'\broli\s+nadan\w*\s+na\s+nizszym\s+poziomie[^.;\n]{0,70}\bpolityka\s+nie\s+laczy\s+rol',body))
        elif kind=='nat':
            bad=bool(re.search(r'\bbram\w*\s+nat\s+wraz\s+z\s+tras\w*\s+domysln\w*\s+wskazujac\w*\s+na\s+nia',body))
        elif kind=='quotas':
            bad=bool(re.search(r'\brozloz\w*[^.;\n]{0,50}\bkilka\s+stref\s*/\s*region\w*\s*\(kwoty\s+sumuj\w*',body))
        elif kind=='scope':
            bad=bool(re.search(r'\bwaskim\s+zakres\w*\s*\(scope\)[^.;\n]{0,90}\bwystarczy\w*\s+nadac',body))
        elif kind=='map':
            bad=bool(re.search(r'\bodczyt\w*\s+z\s+mapy[^.;\n]{0,110}\btyp\s+wyniku\s+bywa\s+niepusty',body))
        elif kind=='grain':
            bad=bool(re.search(r'\bwspoln\w*\s+wymiar\w*\s+i\s+wspoln\w*\s+ziarno\s+fakt\w*',body))
        else: raise ValueError(kind)
        return (min(score,.5) if bad else score),('wskazana historyczna sprzeczność | ' if bad else '')+detail
    evaluate.requires=getattr(base,'requires',[])
    return evaluate
