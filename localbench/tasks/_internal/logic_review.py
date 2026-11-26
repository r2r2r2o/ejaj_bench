"""Celowana poprawka F0244, nie ogólny weryfikator logiczny."""
import re
from localbench.util import fold_diacritics


def implication_guard(base):
    def evaluate(text, reference=''):
        original, detail = base(text, reference)
        body = fold_diacritics(text or '').lower()
        # Wymagamy niezależnych sygnałów prawidłowości pierwotnego wniosku,
        # negacji odwrotności oraz kontrprzykładu; żaden nie jest pełnym
        # rozpoznawaniem znaczenia naturalnego języka.
        forward = bool(re.search(r'\b(?:pierwsz\w*\s+(?:wniosek|rozumowan\w*)\s+jest\s+(?:poprawn\w*|prawidlow\w*)|modus\s+ponens)\b', body))
        reverse = bool(re.search(r'\bodwrotnosc\w*\s+(?:nie\s+(?:jest\s+uprawnion\w*|wynika|zachodzi|musi\s+byc\s+prawdziw\w*)|jest\s+nieuprawnion\w*)\b', body))
        witness = bool(re.search(r'\b(?:ktos|osob\w*)\b[^.;\n]{0,100}\b(?:mogl\w*|moze)\s+(?:nie\s+zdac|oblac|nie\s+zdaw\w*)\b', body))
        linked = bool(re.search(r'\b(?:notatek|notatk\w*|notatkami)\b', body) and re.search(r'\b(?:egzamin\w*|zdala|zdal\w*)\b', body))
        contrad = bool(re.search(r'\b(?:pierwsz\w*\s+(?:wniosek|rozumowan\w*)\s+(?:jest\s+)?(?:niepoprawn\w*|bledn\w*)|odwrotnosc\s+(?:jest\s+poprawn\w*|wynika\s+z\s+przeslanki))\b', body))
        if contrad:
            return min(original, .4), 'wykryto sprzeczny wniosek | '+detail
        if forward and reverse and witness and linked:
            return max(original, 1.0), 'poprawny wniosek, negacja odwrotnosci i kontrprzyklad'
        return original, detail
    return evaluate


def boxes_guard(base):
    def evaluate(text,reference=''):
        original,detail=base(text,reference)
        body=fold_diacritics(text or '').lower()
        # Odczyt wybranych zapisów pierwszej gałęzi: owoc jabłko,
        # pudełko etykietowane gruszki, reszta oraz symetria. Nie jest to
        # rozstrzyganie dowolnej narracji ani dowód semantyczny.
        draw=bool(re.search(r'\b(?:losuj\w*|wyciag\w*|wyjm\w*|pobier\w*)\s+(?:jeden\s+owoc\s+)?z\s+pudelka\s+[„"\']?jablka\s+i\s+gruszki',body))
        uniform=bool(re.search(r'\b(?:jednorodn\w*|same\s+(?:jablka|gruszki)|jednego\s+gatunku)\b',body))
        apple=bool(re.search(r'\bjablko\s+(?:oznacza|to|wskazuje\s+na)\s+same\s+jablka\b',body))
        pears=bool(re.search(r'\bpudelko\s+[„"\']?gruszki[”"\']?\s+(?:ma|zawiera|to)\s+(?:wtedy\s+)?mieszank\w*\b',body))
        third=bool(re.search(r'\btrzecie\s+pudelko\s+(?:to\s+|zawiera\s+|ma\s+)?same\s+gruszki\b',body))
        symmetric=bool(re.search(r'\b(?:symetryczn\w*|analogiczn\w*|zamieniam\w*\s+obie\s+nazwy\s+owocow)\b',body) and re.search(r'\bgruszk\w*\b',body))
        wrong=bool(re.search(r'\bjablko\s+(?:oznacza|to)\s+same\s+gruszki\b|\bpudelko\s+[„"\']?gruszki[”"\']?\s+(?:ma|zawiera|to)\s+(?:wtedy\s+)?same\s+gruszki\b',body))
        if wrong:
            return min(original,.4),'jawnie bledne przypisanie owocu lub etykiety | '+detail
        if all((draw,uniform,apple,pears,third,symmetric)):
            return max(original,1.0),'rozpoznana poprawna galaz i symetria'
        return original,detail
    _req=getattr(base,'requires',None)
    if _req is not None:
        evaluate.requires=_req
    return evaluate
