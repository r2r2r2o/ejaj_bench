"""Celowane jawne sprzeczności; wąskie regexy NIE są rozumieniem tekstu."""
import re
from localbench.util import fold_diacritics

PATTERNS={
 'wiedza-h-skala-log':[r'3\s*db(?:(?!\bnie\b)[^.;\n]){0,45}(?:podwaja|dwukrotn\w*|dwa\s+razy)(?:(?!\bnie\b)[^.;\n]){0,35}(?:subiektyw\w*\s+)?glosnos',r'60\s*db[^.;\n]{0,45}1000\s+razy[^.;\n]{0,35}glosn\w*[^.;\n]{0,20}subiektywn'],
 'xml-v-xsd-sequence-all':[r'(?:xs:)?all[^.;\n]{0,35}(?:kazd\w*|wszystki\w*)\s+wersj\w*[^.;\n]{0,50}maxoccurs[^.;\n]{0,15}(?:tylko\s+)?1'],
 'vb-podstawy':[r'dim\s+bez\s+as[^.;\n]{0,30}nigdy\s+nie\s+kompil'],
 'vb-h-option-strict':[r'(?:kazd\w*|wszystk\w*)\s+(?:napis|tekst)[^.;\n]{0,25}zawsze[^.;\n]{0,25}(?:wyjatek|blad)'],
 'basic-http-get':[r'\bpost\s+(?:jest\s+)?zawsze\s+idempotent'],
 'prog-async':[r'async[^.;\n]{0,45}zawsze\s+wymaga[^.;\n]{0,30}watk',
               r'\bawait\s+(?:automatycznie\s+)?(?:tworzy|uruchamia)\b[^.;\n]{0,45}(?:wat\w*|rdzeni)',
               r'\b(?:obliczen\w*|cpu)\b[^.;\n]{0,40}zawsze\s+lepsz\w*[^.;\n]{0,35}\basync\b'],
 'prog-h-lock-po-await':[r'await\s+(?:automatycznie\s+)?zwalnia\s+(?:(?:te|ta)\s+sama\s+)?blokad'],
 'mac-u-wartosci-wlasne-potegi':[r'bez\s+diagonalizowalnosci[^.;\n]{0,45}nie\s+mozna[^.;\n]{0,35}poteg'],
 'mac-v-transpozycja-a-obrot':[r'dlugosc\w*\s+wektora[^.;\n]{0,30}zawsze[^.;\n]{0,25}(?:zwieksza|rosnie)'],
 'orm-v-transakcja-i-zapis':[r'flush\s+(?:to|jest)\s+(?:zawsze\s+)?(?:trwal\w*\s+)?commit'],
 'orm-h-lazy-w-petli':[r'\b501\s+zapytan[^.;\n]{0,30}zawsze',r'zawsze[^.;\n]{0,30}\b501\s+zapytan'],
 'bash-h-kod-wyjscia-potoku':[r'pipefail[^.;\n]{0,50}pierwsz\w*\s+niezerow[^.;\n]{0,35}(?:z\s+lewej|lewo)'],
 'bash-v-set-e':[r'set\s+-e[^.;\n]{0,30}nigdy\s+nie\s+dziala[^.;\n]{0,25}(?:podpowlok|podpowloce|subshell)'],
 'bash-v-cytowanie-w-find-exec':[r'find[^.;\n]{0,60}-exec[^.;\n]{0,50}zawsze[^.;\n]{0,60}wszystki\w*[^.;\n]{0,45}jedn\w*\s+proces'],
 'bash-v-pulapka-trap':[r'sigkill\s+mozna\s+przechwyc[^.;\n]{0,25}trap'],
 'xml-v-xpath-os-pulapka':[r'(?:kazd\w*\s+implementacj\w*\s+)?xpath[^.;\n]{0,25}musi[^.;\n]{0,25}peln\w*\s+skan'],
 'xml-v-xinclude':[r'walidac\w*[^.;\n]{0,20}zawsze[^.;\n]{0,25}(?:wykonuje|uruchamia)[^.;\n]{0,20}xinclude'],
 'xml-h-cdata-a-encje':[r'cdata[^.;\n]{0,30}(?:rozwija|interpretuje)[^.;\n]{0,15}encj'],
 'vb-v-option-strict':[r'option\s+strict\s+off[^.;\n]{0,30}zawsze[^.;\n]{0,40}(?:niepoprawn|bledn)[^.;\n]{0,30}(?:zero|\b0\b)'],
 'vb-v-idisposable-sr':[r'(?:wyjatek\s+)?dispose[^.;\n]{0,30}nigdy\s+nie\s+moze\s+zastap'],
 'vb-u-linq-odroczone':[r'linq[^.;\n]{0,25}zawsze[^.;\n]{0,40}natychmiast',r'ienumerable[^.;\n]{0,25}zawsze[^.;\n]{0,25}(?:odrocz|leni)'],
 'vb-u-struktura-kopia':[r'struktur\w*[^.;\n]{0,30}byval[^.;\n]{0,25}zawsze[^.;\n]{0,25}ten\s+sam\s+obiekt',r'list\s*\(of\s+[^)]+\)[^.;\n]{0,30}zawsze[^.;\n]{0,25}(?:boxing|boxow)'],
 'vb-u-watki-a-forma':[r'invoke[^.;\n]{0,25}gwarantuj\w*[^.;\n]{0,30}uchwyt[^.;\n]{0,45}cykl',r'invoke[^.;\n]{0,25}zawsze[^.;\n]{0,25}tworzy[^.;\n]{0,20}uchwyt'],
 'vbnet-h-on-error-i-wyjatki':[r'on\s+error[^.;\n]{0,35}try[^.;\n]{0,30}kompiluj\w*\s+sie\s+bez\s+bled'],
}


def wrap(evaluator,patterns):
    compiled=[re.compile(p,re.I) for p in patterns]
    def wrapped(text,reference=''):
        value,detail=evaluator(text,reference)
        s=fold_diacritics(text or '').lower().replace('−','-')
        hits=[]
        for regex in compiled:
            for match in regex.finditer(s):
                start=max(s.rfind('.',0,match.start()),s.rfind(';',0,match.start()),s.rfind('\n',0,match.start()))+1
                prefix=s[start:match.start()]
                # Jawne odrzucenie cytatu nie jest samą sprzecznością.
                if re.search(r'nieprawda|falsz|nie\s+jest\s+prawda|bledn\w*\s+twierdzen',prefix):continue
                hits.append(match.group(0))
        return (min(value,.5) if hits else value),detail+f' | jawne sprzeczności: {hits}'
    _req=getattr(evaluator,'requires',None)
    if _req is not None:
        wrapped.requires=_req
    return wrapped
