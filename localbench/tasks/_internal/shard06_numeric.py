"""Ograniczone kontrole zadanych formatów liczbowych F0240/F0245."""
import re
from decimal import Decimal, InvalidOperation
from localbench.util import fold_diacritics

_NUM = r'[+-]?\d+(?:[.,]\d+)?(?:\s*(?:[eE][+-]?\d+|[×x*·]\s*10\s*\^\s*[+-]?\d+))?'

def number(s):
    s=re.sub(r'\s+', '', s).replace(',', '.')
    s=re.sub(r'[×x*·]10\^','e',s)
    try: return Decimal(s)
    except InvalidOperation: return None

def numeric(case):
    def ev(text, reference=''):
        body=fold_diacritics(text or '').lower()
        if case=='ohm': fields=[('i',r'\bi\s*=\s*('+_NUM+r')\s*a\b',Decimal('3')),('p',r'\bp\s*=\s*('+_NUM+r')\s*w\b',Decimal('36'))]
        elif case=='weight': fields=[('ziemia',r'\bziemia\s*:\s*('+_NUM+r')\s*n\b',Decimal('98.1')),('ksiezyc',r'\bksiezyc\s*:\s*('+_NUM+r')\s*n\b',Decimal('16.2'))]
        elif case=='resistance': fields=[('r',r'\br\s*=\s*('+_NUM+r')\s*(?:ω|om(?:ow|y)?)',Decimal('.85'))]
        else: fields=[('wynik',r'\bwynik\s*:\s*([+-]?\d+[.,]\d{2})(?![\d.,])',Decimal('3.83'))]
        hits=[]
        for label,pat,target in fields:
            matches=re.findall(pat,body,re.I)
            valid=len(matches)==1 and number(matches[0])==target
            if case=='mean':
                # Numer po każdej etykiecie, również liczba całkowita, jest
                # znaczący. Nie nagradzaj odrzuconej wartości przy etykiecie.
                from localbench.util import has_asserted_number
                all_labeled=re.findall(r'\bwynik\s*:\s*('+_NUM+r')',body,re.I)
                valid=valid and len(all_labeled)==1 and has_asserted_number(text or '',float(target),.0001)
            hits.append((label,valid))
        return (1.0 if all(v for _,v in hits) else 0.0), ' | '.join(f'{k}={v}' for k,v in hits)
    return ev


def sequence(case):
    expected={'heap':[1,3,8,5], 'bst':[50,30,20,40,70,60,80]}[case]
    def ev(text,reference=''):
        body=text or ''
        # Nie traktuj jawnie zanegowanej etykiety jako odpowiedzi końcowej.
        # To tylko wybrany przypadek negacji, nie analiza całego znaczenia.
        label=r'kopiec' if case=='heap' else r'pre[- ]?order'
        if re.search(r'(?i)\bnie\s+'+label+r'\s*:',body):
            return 0.0,'jawna negacja etykiety wyniku'
        plain=fold_diacritics(body).lower()
        # Negacja odnosi się do przedstawionego wyniku, a nie poprzedniego błędu.
        for match in re.finditer(r'\b(?:(?:ten|podany|powyzszy)\s+wynik|(?:ta|podana|powyzsza)\s+odpowiedz)\s+jest\s+(?:bledn\w*|niepoprawn\w*|falszyw\w*)\b',plain):
            prefix=plain[max(0,match.start()-150):match.start()]
            has_label=bool(re.search(r'\b'+label+r'\s*:[^\n]{0,130}$',prefix))
            denied=bool(re.search(r'\bnie\s+jest\s+prawda\s*,?\s*ze\s*$',prefix))
            if has_label and not denied:
                return 0.0,'jawne odrzucenie podanego wyniku'
        if case=='heap':
            found=re.findall(r'(?i)\bkopiec\s*:\s*\[([^\]]*)\]',body)
        else:
            # Wynik zajmuje jedną linię: wolno dopisać objaśnienie w nawiasie
            # lub po pauzie, lecz nie wolno ignorować błędnej końcówki listy.
            lines=re.findall(r'(?im)\bpre[- ]?order[ \t]*:[ \t]*([^\r\n]*)',body)
            if len(lines)!=1: return 0.0,'wymagana jedna oznaczona sekwencja'
            line=lines[0].strip()
            match=re.fullmatch(r'(\[[ \t]*-?\d+(?:[ \t]*,[ \t]*-?\d+)*[ \t]*\]|-?\d+(?:[ \t]*,[ \t]*-?\d+)*)(?:[ \t]*(?:\([^\r\n]*\)[.]?|[—–][^\r\n]*|[.][ \t]*))?',line)
            if not match: return 0.0,'nieprawidłowa lub niepełna linia wyniku'
            found=[match.group(1).strip('[]')]
        if len(found)!=1: return 0.0,'wymagana jedna oznaczona sekwencja'
        region=found[0].strip()
        if not re.fullmatch(r'\s*-?\d+(?:\s*,\s*-?\d+)*\s*',region): return 0.0,'nieprawidłowa lista'
        got=[int(x.strip()) for x in region.split(',')]
        return (1.0 if got==expected else 0.0),f'pełna sekwencja={got}'
    return ev
