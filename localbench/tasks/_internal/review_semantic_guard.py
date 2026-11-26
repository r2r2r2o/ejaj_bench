"""Wąskie zabezpieczenia F0254–F0256; nie parser semantyczny."""
import re
from localbench.util import fold_diacritics


def _asserted(text, pattern):
    for match in re.finditer(pattern, text):
        prefix=text[max(0,match.start()-55):match.start()]
        if re.search(r'\b(?:nie\s+jest\s+prawda\s*,?\s*ze|nieprawda\s*,?\s*ze|bledne\s+twierdzenie\s*:)\s*$',prefix):
            continue
        return True
    return False


def guard(base, case):
    def ev(text, reference=''):
        score,detail=base(text,reference)
        body=fold_diacritics(text or '').lower()
        if case=='index':
            bad=_asserted(body,r'\bindeks\s+(?:zlozon\w*|wielokolumnow\w*)\s+(?:dziala|moze\s+(?:dzialac|byc\s+uzyt\w*))\s+tylko\s+(?:wtedy\s*,?\s*)?(?:gdy|jesli|kiedy)\b[^.;\n]{0,130}\b(?:prefiks\w*|pierwsz\w*\s+kolumn\w*|wiodac\w*\s+kolumn\w*)')
        elif case=='ranking':
            bad=_asserted(body,r'\b(?:bufor\w*|widok\w*|cache)\b[^.;\n]{0,70}\b(?:odswiezan\w*|aktualizowan\w*)\s+(?:okresowo|cyklicznie|co\s+\d+)')
        elif case=='load':
            bad=_asserted(body,r'\bpo\s+dodaniu\s+100\s*000\s*(?:element\w*\s*)?[—–,:-]?\s*(?:wynosi\s*)?10\b(?!\s*000|\s*/|\s*[.,]\d)')
        else:
            raise ValueError(case)
        return (min(score,.5),'wybrane sprzeczne twierdzenie | '+detail) if bad else (score,detail)
    ev.requires=getattr(base,'requires',[])
    return ev
