import re
from localbench.util import fold_diacritics

def wrap(base,case):
    def ev(text,reference=''):
        score,detail=base(text,reference);body=fold_diacritics(text or '').lower()
        if case=='root': bad=bool(re.search(r'oba\s+wzory\s+wskazuja\s+to\s+samo',body))
        else: bad=bool(re.search(r'odporn\w*\s+z\s+natury\s*\(kopiec',body))
        return (min(score,.5),'rozpoznana wybrana sprzeczność | '+detail) if bad else (score,detail)
    return ev


def complexity(text,reference=''):
    body=(text or '').lower()
    # Każda etykieta tylko raz; dzięki temu drugi, sprzeczny wynik nie znika
    # nawet wówczas, gdy ma inną lub nieparsowalną postać.
    labels=re.findall(r'\b([abc])\s*:',body)
    found=re.findall(r'\b([abc])\s*:\s*o\s*\(((?:[^()]|\([^()]*\))*)\)',body)
    values={}
    digits=str.maketrans('₀₁₂₃₄₅₆₇₈₉','0123456789')
    for label,expr in found:
        expr=re.sub(r'\s+','',expr)
        expr=re.sub(r'log([₀₁₂₃₄₅₆₇₈₉]+)',lambda m:'log_'+m.group(1).translate(digits),expr)
        values.setdefault(label,[]).append(expr)
    b=values.get('b',[])
    log=bool(len(b)==1 and re.fullmatch(r'(?:log(?:_(?:[2-9]|[1-9][0-9]+))?|ln)(?:n|\(n\))',b[0]))
    good=(sorted(labels)==['a','b','c'] and values.get('a')==['1'] and
          values.get('c')==['n'] and log)
    return (1.0 if good else 0.0),f'związane wartości={values}'


def amortized(base):
    def ev(text,reference=''):
        score,detail=base(text,reference);body=fold_diacritics(text or '').lower()
        bad=False
        for m in re.finditer(r'\bamortyzowan\w*\s+koszt[^.;\n]{0,90}\b(?:logarytmiczn\w*|o\s*\(\s*log\s*n\s*\))',body):
            if not re.search(r'\bnie\s*$',body[max(m.start(),m.end()-30):m.end()-len(m.group().split()[-1])]): bad=True
        return (min(score,.5),'bledna relacja kosztu amortyzowanego | '+detail) if bad else (score,detail)
    return ev
