"""Wąskie kontrole sprzecznych stwierdzeń; nie zastępują uruchomienia WinForms."""
import re
from localbench.util import fold_diacritics

def wrap(base,case):
    def ev(text,reference=''):
        score,detail=base(text,reference);body=fold_diacritics(text or '').lower()
        if case=='dispose': bad=bool(re.search(r'zwolnienie\s+czeka\s+na\s+gc',body))
        elif case=='bindinglist': bad=bool(re.search(r'datagridview\.refresh\s*\(\s*\)\s+po\s+zmianie',body) or re.search(r'kolekcji\s+implementujacej\s+`?inotifycollectionchanged',body))
        elif case=='timer': bad=bool(re.search(r'reentrancy\s+kolejkowa',body))
        elif case=='enter': bad=bool(re.search(r'enter\s+w\s+polu\s+jednolinijkowym\s+nie\s+trafia\s+do\s+zdarzenia\s+`?keydown',body))
        else: bad=False
        return (min(score,.5),'rozpoznana wybrana sprzeczność | '+detail) if bad else (score,detail)
    return ev
