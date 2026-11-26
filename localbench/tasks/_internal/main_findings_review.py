"""Wąskie strażniki wybranych jawnych twierdzeń F0112/F0114/F0136.

Nie zastępują analizy semantycznej; działają dla ograniczonych form zdań.
"""
import re
from localbench.util import fold_diacritics


def _positive(body, pattern):
    for m in re.finditer(pattern,body):
        prefix=body[max(0,m.start()-50):m.start()]
        if re.search(r'\b(?:nieprawda\s*,?\s*ze|nie\s+jest\s+prawda\s*,?\s*ze|bledne\s+twierdzenie\s*:)\s*$',prefix):
            continue
        return True
    return False


def guard(base,case):
    def evaluate(text,reference=''):
        score,detail=base(text,reference)
        body=fold_diacritics(text or '').lower()
        if case=='latency':
            wrong=_positive(body,r'\b(?:wszystkie\s+zadani\w*|wszystkie\s+zadania|wszystkie\s+zad\w*)[^.;\n]{0,100}\b(?:kilkaset|kilkuset)\s+milisekund\b')
            wrong |= _positive(body,r'\b(?:awaria|incydent)\s+(?:natychmiast|zawsze|na\s+pewno)\s+przesuw\w*\s+ogon\b')
        elif case=='threshold':
            wrong=_positive(body,r'\bdetektor\s+progow\w*\s+porownuje\s+wartosc\s+z\s+progiem\s*,?\s*wiec\s+wolny\s+dryf[^.;\n]{0,70}\bprzechodzi\s+niezauwazon\w*')
        elif case=='parallel':
            wrong=_positive(body,r'\b(?:rownolegly\s+potok|parallelstream)\s+domyslnie\s+nie\s+zachowuje\s+kolejnosc\w*')
        elif case=='simpson':
            wrong=_positive(body,r'\bto\s+paradoks\s+simpsona\b')
            wrong |= _positive(body,r'\by\s+(?:leczylo|mialo|dostalo)\s+wiecej\s+(?:pacjentow\s+)?ciezkich\b')
        else:
            raise ValueError(case)
        return (min(score,.5),'wybrane sprzeczne twierdzenie | '+detail) if wrong else (score,detail)
    return evaluate
