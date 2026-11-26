"""Wąski strażnik sprzeczności w F0212; nie jest analizą semantyczną."""
import re
import unicodedata
from localbench.util import fold_diacritics

def backtracking(base):
    def ev(text, reference=''):
        score,detail=base(text,reference)
        body=fold_diacritics(text or '').lower()
        wrong=(re.search(r'\bnie\s+usuwaj\s+zagniezdz\w*',body) or
               re.search(r'\bre2\s+nie\s+(?:pomaga|eliminuje\s+backtracking)',body))
        return (min(score,.5) if wrong else score), ('sprzeczne zalecenie F0212: ' if wrong else '')+detail
    ev.requires=getattr(base,'requires',[])
    return ev

def capital_lines(base):
    """Sprawdzenie literalnego formatu oraz 4 par, bez fragmentów typu 'Canberra/Oslo'."""
    allowed={'australia': {'canberra'}, 'kanada': {'ottawa'}, 'canada': {'ottawa'},
             'brazylia': {'brasilia'}, 'brazil': {'brasilia'}, 'brasil': {'brasilia'},
             'indie': {'new delhi','nowe delhi','delhi'}, 'india': {'new delhi','nowe delhi','delhi'}}
    canonical={'canada':'kanada','brazil':'brazylia','brasil':'brazylia','india':'indie'}
    def ev(text,reference=''):
        lines=(text or '').strip().splitlines()
        seen=set()
        for line in lines:
            bits=line.split(':')
            if len(bits)!=2:
                return 0.0,'oczekiwano czterech linii Państwo: stolica'
            key,value=(''.join(ch for ch in unicodedata.normalize('NFKD', fold_diacritics(x.strip().lower())) if not unicodedata.combining(ch)) for x in bits)
            if key not in allowed or value not in allowed[key]:
                return 0.0,'nieprawidłowa para państwo: stolica'
            seen.add(canonical.get(key,key))
        good=len(lines)==4 and seen=={'australia','kanada','brazylia','indie'}
        return (1.0 if good else 0.0),'cztery poprawne pary' if good else 'niekompletny zestaw państw'
    return ev


def year_lines(base):
    def ev(text,reference=''):
        lines=(text or '').strip().splitlines()
        score,detail=base(text,reference)
        if len(lines)!=3 or any(not re.fullmatch(r'\d{4}',line.strip()) for line in lines):
            return 0.0,'wymagane trzy osobne linie zawierające same lata'
        return (1.0 if score==1 else 0.0),detail
    return ev
