"""Wąska kontrola przeciwprzykładu F0221, nie ogólna analiza przykładów."""
import re
from localbench.util import fold_diacritics


def guard(base):
    def evaluate(text, reference=''):
        score, detail=base(text,reference)
        body=fold_diacritics(text or '').lower()
        labels=list(re.finditer(r'\b(server|client)\s+streaming\b',body))
        bad=[]
        for i,label in enumerate(labels):
            end=labels[i+1].start() if i+1<len(labels) else len(body)
            part=body[label.end():end].split('bidirectional')[0]
            # Wyłącznie jawne twierdzenia, że przeciwna strona wysyła
            # strumień, a druga dokładnie jedno żądanie lub odpowiedź.
            if re.search(r'\b(?:nieprawda|nie\s+jest\s+prawda|bledn\w*\s+twierdzen\w*)\b',part):
                continue
            client_many=bool(re.search(r'\bklient\s+wysyla\s+(?:kolejne|wiele|wielu|strumien)\b',part))
            server_one=bool(re.search(r'\bserwer\s+(?:zwraca|wysyla)\s+(?:jeden|jedna|pojedyncz\w*)\b',part))
            client_one=bool(re.search(r'\bklient\s+wysyla\s+(?:jedno|jeden|pojedyncz\w*)\b',part))
            server_many=bool(re.search(r'\bserwer\s+(?:zwraca|wysyla)\s+(?:wiele|kolejne|strumien)\b',part))
            if (label.group(1)=='server' and client_many and server_one) or (label.group(1)=='client' and client_one and server_many):
                bad.append(label.group(1))
        return (min(score,0.0),'odwrocona strona strumienia: '+','.join(bad)+' | '+detail) if bad else (score,detail)
    return evaluate
