"""Wąska kontrola F0275, nie jest parserem całej semantyki SOAP."""
import re
from localbench.util import fold_diacritics

def fault_body(base):
    def ev(text,reference=''):
        score,detail=base(text,reference)
        b=fold_diacritics(text or '').lower()
        # Wymagamy jawnego związku Fault z Body, zamiast samej obecności słów.
        place=r'(?:body|ciele|cialo|cia?la)'
        positive=bool(re.search(r'\bfault\b[^.;\n]{0,55}\b(?:w|we|in)\s+'+place+r'\b',b) or re.search(r'\b(?:w|we|in)\s+'+place+r'\b[^.;\n]{0,55}\bfault\b',b))
        negated=bool(re.search(r'\bfault\b[^.;\n]{0,30}\bnie\s+(?:jest|wystepuje|znajduje\s+sie)\s+w\s+'+place+r'\b',b) or re.search(r'\bfault\b[^.;\n]{0,70}\bheader\b[^.;\n]{0,30}\b(?:a|ale)\s+nie\s+w\s+'+place+r'\b',b))
        return (score,detail) if positive and not negated else (min(score,.5),'brak potwierdzonej lokalizacji Fault w Body | '+detail)
    return ev
